"""Offline file-localization accuracy on the 129 public tasks (Pod C).

For each task, rank the repo's source files from the issue text alone and
check whether the files changed by the reference patch appear in the top k.
No model, GPU, or Kaggle submission needed — only tasks.jsonl, graphs/ and
embeddings/ under data/raw/.

Methods (mirroring what the agent can actually do in the sandbox):
  grep      BM25 over each file's source text (≈ the agent's `git grep`)
  names     BM25 over symbol names only (≈ `search_similar_code` with a
            free-text query, which falls back to name-token overlap)
  embed     seed symbols named in the issue → rank all symbols by cosine
            similarity to the seeds (≈ `search_similar_code(symbol)`)
  hybrid    reciprocal-rank fusion of grep + embed

Usage (repo root):  python experiments/retrieval/localization_eval.py
"""

import argparse
import collections
import json
import math
import re
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
KS = (1, 5, 10)
STOP = set(
    "the and for with that this from are was were not but have has had you your can "
    "use used using when what which will would should could there their then than "
    "into also just like only does did any all one some more most other such been "
    "being here how why where who get set new see issue error example code python "
    "file line return value true false none self def class import pull request".split()
)


def words(text):
    """Lowercase tokens, with snake_case and CamelCase split apart."""
    text = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", text)
    return [w for w in re.findall(r"[a-z][a-z0-9]{2,}", text.lower()) if w not in STOP]


def gold_files(patch):
    """Dotted module paths of non-test .py files the patch modifies (new files excluded)."""
    out = set()
    for block in re.split(r"^--- ", patch, flags=re.M)[1:]:
        path = block.split("\n", 1)[0].strip()
        if path == "/dev/null" or not path.endswith(".py"):
            continue
        if re.search(r"^@@ -0,0 ", block, flags=re.M) and not re.search(r"^@@ -[1-9]", block, flags=re.M):
            continue  # file created by the patch — nothing to retrieve
        path = re.sub(r"^a/", "", path)[:-3]
        path = re.sub(r"/__init__$", "", path)
        if re.search(r"(^|/)tests?/|(^|/)test_[^/]*$|_test$", path):
            continue
        out.add(path.replace("/", "."))
    return out


def module_of(node_id, ids):
    """Module = the dotted prefix before the first component that is itself a node."""
    parts = node_id.split(".")
    for i in range(1, len(parts)):
        if ".".join(parts[: i + 1]) in ids:
            return ".".join(parts[:i])
    return ".".join(parts[:-1]) or node_id


def resolve(gold, modules):
    """Map a gold file path onto the graph's module names (graphs drop src/, docs_src/)."""
    parts = gold.split(".")
    for cand in (gold, ".".join(parts[1:])):
        if cand in modules:
            return cand
    return None


class BM25:
    def __init__(self, docs, k1=1.2, b=0.75):
        self.tf = [collections.Counter(d) for d in docs]
        self.len = [len(d) for d in docs]
        self.avg = sum(self.len) / max(len(docs), 1)
        df = collections.Counter(w for d in self.tf for w in d)
        n = len(docs)
        self.idf = {w: math.log(1 + (n - c + 0.5) / (c + 0.5)) for w, c in df.items()}
        self.k1, self.b = k1, b

    def scores(self, query):
        q = set(query) & self.idf.keys()
        out = np.zeros(len(self.tf))
        for i, tf in enumerate(self.tf):
            norm = self.k1 * (1 - self.b + self.b * self.len[i] / self.avg)
            out[i] = sum(self.idf[w] * tf[w] * (self.k1 + 1) / (tf[w] + norm) for w in q if w in tf)
        return out


def rank_modules(node_scores, node_mod):
    """Files ranked by their best-scoring symbol; zero-score files are not ranked."""
    best = {}
    for nid, s in node_scores.items():
        m = node_mod[nid]
        if s > 0 and s > best.get(m, 0):
            best[m] = s
    return sorted(best, key=best.get, reverse=True)


def rrf(*rankings, k=60):
    score = collections.Counter()
    for r in rankings:
        for i, m in enumerate(r):
            score[m] += 1 / (k + i + 1)
    return [m for m, _ in score.most_common()]


def evaluate(task, graph, emb):
    nodes = {n["id"]: n for n in graph["nodes"]}
    ids = set(nodes)
    node_mod = {nid: module_of(nid, ids) for nid in ids}
    # Candidate files: library/docs source only — the agent must not edit tests
    keep = {nid for nid, m in node_mod.items() if not re.match(r"(tests?|testing)(\.|$)", m)}
    modules = sorted({node_mod[n] for n in keep})
    gold = {g for g in (resolve(x, set(modules)) for x in gold_files(task["patch"])) if g}
    if not gold:
        return None

    issue = task["problem_statement"]
    q = words(issue)

    # grep: one document per file (all its symbols' source)
    mod_text = collections.defaultdict(list)
    for nid in keep:
        mod_text[node_mod[nid]] += words(nid) + words(nodes[nid].get("text", ""))
    bm = BM25([mod_text[m] for m in modules])
    s = bm.scores(q)
    grep = [modules[i] for i in np.argsort(-s) if s[i] > 0]

    # names: one document per symbol (name tokens only)
    keep_l = sorted(keep)
    bmn = BM25([words(n) for n in keep_l])
    sn = bmn.scores(q)
    names = rank_modules(dict(zip(keep_l, sn)), node_mod)

    # embed: seeds = symbols whose short name appears verbatim in the issue
    idents = set(re.findall(r"[A-Za-z_][A-Za-z0-9_]{3,}", issue))
    seeds = [n for n in keep_l if n in emb and n.split(".")[-1] in idents]
    if seeds:
        vecs = np.stack([emb[n] for n in keep_l if n in emb])
        vecs /= np.linalg.norm(vecs, axis=1, keepdims=True) + 1e-9
        have = [n for n in keep_l if n in emb]
        seed_v = vecs[[have.index(x) for x in seeds]]
        sim = (vecs @ seed_v.T).max(axis=1)
        embed = rank_modules(dict(zip(have, sim + 1)), node_mod)  # +1 keeps all cosines > 0
    else:
        embed = names  # no named symbol to anchor on → same fallback the tool uses

    ranked = {"grep": grep, "names": names, "embed": embed, "hybrid": rrf(grep, embed)}
    return {
        "id": task["instance_id"],
        "repo": task["repo"].split("/")[1],
        "n_gold": len(gold),
        "n_files": len(modules),
        "seeded": bool(seeds),
        **{f"{m}@{k}": int(bool(gold & set(r[:k]))) for m, r in ranked.items() for k in KS},
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default=str(ROOT / "logs" / "experiments" / "localization_accuracy.md"))
    args = ap.parse_args()

    tasks = [json.loads(l) for l in open(RAW / "tasks.jsonl")]
    split = json.load(open(ROOT / "data" / "splits" / "local_split.json"))
    val = set(split["val_ids"])

    rows, skipped = [], []
    for t in tasks:
        key = f"{t['repo'].split('/')[1]}_{t['base_commit']}"
        gpath, epath = RAW / "graphs" / f"{key}.json", RAW / "embeddings" / f"{key}.npz"
        if not gpath.exists() or not epath.exists():
            skipped.append((t["instance_id"], "no graph/embeddings"))
            continue
        r = evaluate(t, json.load(open(gpath)), dict(np.load(epath, allow_pickle=False)))
        if r is None:
            skipped.append((t["instance_id"], "changed file is new, or has no functions/classes in the graph"))
            continue
        r["val"] = r["id"] in val
        rows.append(r)

    methods = ["grep", "names", "embed", "hybrid"]

    def table(subset, title):
        lines = [f"### {title} (n = {len(subset)})", "",
                 "| Method | " + " | ".join(f"Acc@{k}" for k in KS) + " |",
                 "|---|" + "---|" * len(KS)]
        for m in methods:
            cells = [f"{100 * np.mean([r[f'{m}@{k}'] for r in subset]):.1f}%" for k in KS]
            lines.append(f"| {m} | " + " | ".join(cells) + " |")
        return lines + [""]

    out = ["# Localization accuracy — offline, 129 public tasks", "",
           "Generated by `experiments/retrieval/localization_eval.py`. "
           "Acc@k = share of tasks where at least one file changed by the reference patch "
           "is in the method's top-k files (test files excluded from candidates and gold).", "",
           "| Method | What it simulates |", "|---|---|",
           "| grep | BM25 over each file's source — the agent's default `git grep` search |",
           "| names | BM25 over symbol names — `search_similar_code` given free text (lexical fallback) |",
           "| embed | Symbols named in the issue as seeds → cosine over provided 256-d embeddings — `search_similar_code(symbol)` |",
           "| hybrid | Reciprocal-rank fusion of grep + embed |", ""]
    out += table(rows, "All scorable tasks")
    out += table([r for r in rows if r["val"]], "Local val split")
    for repo in sorted({r["repo"] for r in rows}):
        out += table([r for r in rows if r["repo"] == repo], f"Repo: {repo}")
    seeded = sum(r["seeded"] for r in rows)
    out += [f"Issues naming at least one indexed symbol (embed has a seed): {seeded}/{len(rows)}. "
            "Unseeded tasks fall back to the `names` ranking.", "",
            f"Skipped {len(skipped)} task(s):", ""] + [f"- `{i}` — {why}" for i, why in skipped]
    Path(args.out).write_text("\n".join(out) + "\n")
    json.dump(rows, open(Path(args.out).with_suffix(".json"), "w"), indent=1)
    print("\n".join(out))


if __name__ == "__main__":
    main()
