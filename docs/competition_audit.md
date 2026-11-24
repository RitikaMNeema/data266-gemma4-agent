# Competition audit — Gemma 4 Developer Agent

**Repository path:** `/Users/ameyakhond/Desktop/DATA 266/Project`  
**Remote:** `https://github.com/RitikaMNeema/data266-gemma4-agent.git`  
**Branch:** `main`  
**Audit date:** 2026-11-16  
**Scope:** local repository inspection only. Kaggle leaderboard re-run: **not run**.

---

## Current repository structure

```text
data266-gemma4-agent/
├── agent/baseline/                 # original Phase 1 baseline package
├── kaggle_submissions/             # zip-ready agent folders (team history)
│   ├── phase1_baseline/
│   ├── phase2_fast_v* /
│   ├── phase2_budgetfit_v* /       # includes team-best budgetfit_v9
│   ├── phase2_retrieval_v2/
│   ├── phase2_lora_v1/             # incomplete adapter weights in git
│   ├── phase2_ritika_* /           # pipeline / ensemble / names-first
│   ├── final_reproducible_v1/      # first upgraded package (LB 0.17)
│   └── final_reproducible_v2/      # stronger single-agent (batching + cookbooks + anti-scratch)
├── notebooks/                      # exploration + NEW build/validate notebooks
├── scripts/                        # NEW: build + validate packaging helpers
├── experiments/                    # budget / LoRA research (not zip roots)
├── data/                           # splits; raw competition data gitignored
├── docs/                           # this audit
├── logs/experiments/               # scores and notes
└── reference_docs/
```

Team packaging path historically: zip a folder under `kaggle_submissions/phase*/` so `agent.yaml` sits at the archive root.

---

## Existing agent architecture

| Variant | Architecture | Notes (from repo docs / GROUP_STATUS) |
|---|---|---|
| `agent/baseline`, `phase1_baseline` | Single LlmAgent | Minimal tools; scored **0.12** |
| `phase2_fast_v3/v4` | Single fast loop | Scored **0.13**; no `write_file` |
| `phase2_budgetfit_v9` | Single Budget-Fit | Team best **0.17** (ref 58405808) |
| `phase2_retrieval_v2` | Single + graph tools | Scored **0.12**; graph tools easy to overuse |
| `phase2_*pipeline*` | SequentialAgent sub-agents | Mixed; pipeline_v2 LB collapse |
| `phase2_*ensemble*` | Parallel locators + fixer | Below best; ParallelAgent instability |
| `phase2_lora_v1` | Single + LoRA path | Scored **0.10**; incomplete weights in git |
| `phase2_multagent_v1` | Multi-agent | Scored **0.08** |

**Decision for this upgrade:** keep a **strong single root repair agent** derived from `phase2_budgetfit_v9` (best documented LB score). Multi-agent / ensemble not used as the final package — they did not beat Budget-Fit and burn more budget.

---

## Existing tools and competition validity

Official harness tools present across variants:

| Tool | Valid for competition | Notes |
|---|---|---|
| `run_command` | Yes | Primary search / compile / pytest |
| `read_file` | Yes | Focused localization |
| `edit_file` | Yes | Preferred edit path |
| `write_file` | Yes | Use sparingly; can pollute patches |
| `get_status` | Yes | Budget awareness |
| `submit_patch` | Yes | Required final action |
| `get_code_neighbors` | Yes | Optional; needs concrete symbol/path |
| `search_similar_code` | Yes | Optional; after a concrete id |
| `get_code_subgraph` | Yes | Optional; after a concrete id |

`budgetfit_v9` declared graph tools but its prompt banned them. The upgraded package **declares** the official tool set and instructs: **rg/`read_file` first; graph tools only after a concrete symbol or dotted path**.

---

## Existing model and adapter declarations

- **Model used throughout team packages:** `gemma-4-31b-it-qat-w4a16-ct` (permitted; enforced in final package).
- **LoRA under `phase2_lora_v1/adapters/main_lora/`:**
  - Present: `adapter_config.json`
  - Missing: `adapter_model.safetensors`
  - **Not included** in the upgraded submission. Empty adapter dirs are not created. Incomplete adapters are not referenced.

---

## Current budget settings (selected variants)

| Package | timeout_seconds | max_tool_calls | max_time_minutes | max_turns |
|---|---:|---:|---:|---:|
| `agent/baseline` | 90 | 30 | 5.0 | 40 |
| `phase2_fast_v4` | 120 | 30 | 6.0 | 40 |
| `phase2_budgetfit_v9` | 240 | 28 | 8 | 80 |
| **final_reproducible_v1 (target)** | **300** | **28** | **8** | **50** |

Competition-wide runtime is shared (~12h). Final package uses 8 minutes / 28 calls per task (fits prior team practice) with `timeout_seconds: 300` and `max_turns: 50`. Not using 15-minute / 60-call configs.

---

## Current packaging path

- Historical: `cd kaggle_submissions/<folder> && zip -r ../submission.zip agent.yaml eval_config.yaml prompts configs …`
- Upload filename on Kaggle must be `submission.zip`.
- **New reproducible path:**
  1. Source package: `kaggle_submissions/final_reproducible_v1/`
  2. Builder: `scripts/build_submission_zip.py`
  3. Validator: `scripts/validate_submission_package.py`
  4. Kaggle: `notebooks/01_build_submission_kaggle.ipynb` → `/kaggle/working/submission.zip`
  5. Kaggle: `notebooks/02_validate_submission_kaggle.ipynb`

---

## Problems that would prevent a valid Kaggle submission

1. **No root-level ready-to-zip “final” package** before this upgrade (many experiment folders; easy to zip the wrong one).
2. **Incomplete LoRA** referenced by `phase2_lora_v1` if someone zips that folder expecting weights that are not in git.
3. **No automated packaging validator** previously — risk of nested zip roots, wrong model string, missing includes, or secrets.
4. **Existing notebooks** (`group4_*`) are exploration / dry-run templates, not a build+validate submission pipeline matching this competition’s ZIP rules.
5. **Budget / prompt drift** across folders (15-call caps, 80 turns, graph bans vs declarations) — easy to ship an inconsistent agent.

---

## Files changed and why (this upgrade)

| Path | Why |
|---|---|
| `docs/competition_audit.md` | This audit. |
| `kaggle_submissions/final_reproducible_v1/*` | First upgraded package; Kaggle submit scored **0.17**. |
| `kaggle_submissions/final_reproducible_v2/*` | Stronger single-agent: no `write_file`, names-first, FastAPI cookbooks, verify loop; default build target. |
| `scripts/validate_submission_package.py` | Pre-flight + ZIP checks (model, includes, adapters, secrets, size, root `agent.yaml`). |
| `scripts/build_submission_zip.py` | Deterministic `submission.zip` builder (defaults to v2). |
| `notebooks/01_build_submission_kaggle.ipynb` | Kaggle GPU build path for v2 architecture. |
| `notebooks/02_validate_submission_kaggle.ipynb` | Kaggle ZIP + architecture validation. |

**Scores:** v1 package LB **0.17** (matched `budgetfit_v9`). v2 package LB: **not run** until submitted. Multi-agent / LoRA / ensemble were not selected (prior LB ≤0.10–0.13).


## Update — final_reproducible_v3 (Phase 3 recovery)

After **v2 LB 0.15**, package **v3** restores the proven single-agent Budget-Fit **v10** architecture with model `gemma-4-31b-it-qat-w4a16-ct`. No multi-agent / LoRA / alternate base model. LB for this folder: **not run** until submitted.
