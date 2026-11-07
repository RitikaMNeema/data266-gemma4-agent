# Gemma 4 Developer Agent

**DATA 266 · Generative AI · Fall 2026 · San José State University**  
Kaggle: [Google — The Gemma 4 Developer Agent](https://www.kaggle.com/competitions/gemma-4-developer-agent) · Repo: [data266-gemma4-agent](https://github.com/RitikaMNeema/data266-gemma4-agent)

Autonomous software-engineering agent on **Gemma 4** (Google ADK). Given a GitHub-style issue and a frozen Python repo, the agent localizes the bug, edits with harness tools, and submits a patch that must pass hidden tests (SWE-bench-style % resolve).

| | |
|---|---|
| **Metric** | % of issues resolved (PASS / FAIL after hidden pytest) |
| **Model** | `gemma-4-31b-it-qat-w4a16-ct` (required) |
| **Submit artifact** | Zip of an agent folder (`agent.yaml` at zip root) — **not** a CSV |
| **Budget** | ~12 hours total · **1 Kaggle submit / day** |
| **Public data** | 129 tasks (FastAPI, Requests, Rich, HTTPX) |
| **Course** | 35 marks (G.1–G.6) · baseline by **Nov 1** · final by **Dec 2** |

**Status:** [`GROUP_STATUS.md`](GROUP_STATUS.md) · **Report:** [`reports/report.md`](reports/report.md) · **Plan:** [`PROJECT_PLAN.md`](PROJECT_PLAN.md)

> **IMPORTANT — team must download the Kaggle dataset**  
> Full competition data is about **~20–21 GB** (includes `snapshots/`).  
> Team standard: **selective set (~880 MB)** → `data/raw/` (gitignored); skip `snapshots/`.  
> Details: [§2.4](#24-competition-data--required-team) · notebook Step 0.

---

## 0.0 Architecture

One architecture for the whole project. Phases only implement pieces of it — we do not redesign later.

![Architecture — Analyzer + Coder ADK agent scored by Kaggle harness](reference_docs/architecture.svg)

### Repository structure

```text
data266-gemma4-agent/
├── README.md
├── GROUP_STATUS.md              ← live checkboxes (update after every Kaggle score)
├── PROJECT_PLAN.md
├── requirements.txt
├── agent/baseline/              ← Phase 1 source
├── experiments/                 ← budgets/ + lora/ only (no duplicate agents)
├── notebooks/group4_gemma4_agent.ipynb        ← bible: exploration, phase notes, data analysis
├── notebooks/group4_kaggle_5task_dryrun.ipynb  ← dry-run template: use this to test any agent on Kaggle
├── kaggle_submissions/
│   ├── phase1_baseline/         ← Phase 1 — scored 0.12
│   ├── phase2_prompting_v1/     ← scored 0.06 — do not resubmit
│   ├── phase2_fast_v1/          ← scored 0.12 (tied baseline)
│   ├── phase2_fast_v2/          ← scored 0.08 — do not resubmit
│   ├── phase2_fast_v3/          ← scored 0.13 (ref 57859685) — do not resubmit
│   ├── phase2_fast_v4/          ← scored 0.13 (tied v3) — do not resubmit
│   ├── phase2_fast_v5/          ← dry-run 4/5 — pending GPU run + LB upload
│   ├── phase2_retrieval_v2/     ← scored **0.12** (ref 58038995) — do not resubmit
│   ├── phase2_multagent_v1/     ← hold (owner Rajesh; Kaggle upload Sneha)
│   ├── evidence/                ← screenshots after scores
│   ├── README.md
│   └── HOW_TO_SUBMIT_BASELINE.md
├── data/
│   ├── raw/                     ← LOCAL ONLY (gitignored)
│   └── splits/local_split.json
├── logs/experiments/
├── reference_docs/              ← architecture.svg, notes, PDFs
└── reports/report.md
```

### 0.0.1 Design rules (fixed)

| Rule | Detail |
|---|---|
| Model | Same Gemma 4 QAT model on every agent / sub-agent |
| Analyzer | **Read-only** — no `edit_file` / `write_file` / `submit_patch` |
| Coder | Owns edits + `submit_patch` |
| Workflow | localize → reproduce → minimal patch → short verify → submit |
| Retrieval | Graph tools + embeddings (not Wikipedia RAG) |
| Budget | ~5 min/task · ~24–28 tool calls (protect the 12 h window) |
| LoRA | **Optional / deferred** — only after prompting + tools plateau **and** we have Kaggle scores; scaffold in `experiments/lora/` (see notebook Phase 2.5) |
| Logging | Every meaningful run → `logs/experiments/experiment_log.csv` |

### 0.0.2 Build roadmap

| Phase | Implements |
|---|---|
| **1** | Coder + core tools + simple prompt → `kaggle_submissions/phase1_baseline/` |
| **2.1** | Plan–act–verify prompts → `phase2_prompting_v1/` (scored 0.06, do not resubmit) |
| **2.1b** | Fast single agent → `phase2_fast_v1/` (scored **0.12**, tied baseline) |
| **2.1c** | Fast v2 → `phase2_fast_v2/` (scored **0.08**; 15-call cap; do not resubmit) |
| **2.1d** | Fast v3 → `phase2_fast_v3/` (submitted Oct 31; 6 min; ref 57859685) |
| **2.1e** | Fast v4 → `phase2_fast_v4/` (no write_file; **0.13** tied v3) |
| **2.2** | Budget variants (~5 min band; avoid 8 min) |
| **2.3** | Graph retrieval on the fast loop → `phase2_retrieval_v2/` (scored **0.12**, ref 58038995; no lift vs 0.13) |
| **2.4** | Analyzer once + coder on the fast loop → `phase2_multagent_v1/` (hold; owner Rajesh; Kaggle upload Sneha) |
| **2.5** | LoRA scaffold (train later if needed) |
| **3–5** | Merge best · report · present |

Local split: **97 train / 32 val**, seed 42 → [`data/splits/local_split.json`](data/splits/local_split.json)

---

## 0.1 Kaggle — team (submit + update status)

Local folders are **not** enough for course marks. The **team** must **upload to Kaggle**, wait for a score, then **update the repo** the same day.

Competition: https://www.kaggle.com/competitions/gemma-4-developer-agent  
Rules (required): https://www.kaggle.com/competitions/gemma-4-developer-agent/rules  
**Limit:** 1 submit / day · artifact = **zip** (not CSV)

### What to submit (zip a folder)

| Order | Phase | Folder to zip | Submit by |
|---|---|---|---|
| 1 | Phase 1 | `kaggle_submissions/phase1_baseline/` | Done — **0.12** |
| 2 | Phase 2 | `kaggle_submissions/phase2_prompting_v1/` | Done — **0.06** (do not resubmit) |
| 3 | Phase 2 | `kaggle_submissions/phase2_fast_v1/` | Done — **0.12** (tied; do not resubmit) |
| 4 | Phase 2 | `kaggle_submissions/phase2_fast_v2/` | Done — **0.08** (do not resubmit) |
| 5 | Phase 2 | `kaggle_submissions/phase2_fast_v3/` | Done — **0.13** (ref 57859685). Do not re-upload. |
| 6 | Phase 2 | `kaggle_submissions/phase2_fast_v4/` | Done — **0.13** (tied v3) |
| 7 | Phase 2 | `kaggle_submissions/phase2_retrieval_v2/` | Done — **0.12** (ref 58038995). Do not resubmit. |
| 8 | Phase 2 | `kaggle_submissions/phase2_multagent_v1/` | Hold (owner Rajesh; Kaggle upload Sneha) |

```bash
cd kaggle_submissions/phase1_baseline
zip -r ../phase1_baseline.zip . -x '*.gitkeep' -x '.DS_Store' -x 'NOTES.md'
python3 -m kaggle competitions submit -c gemma-4-developer-agent \
  -f ../phase1_baseline.zip -m "Group4 Phase1 baseline"
```

### After the score appears — update these (same day)

| # | Update what | Where |
|---|---|---|
| 1 | Score log table (who / date / score) | **This README** §0.1 score log below |
| 2 | Tick Phase 1.5 / 2.7 Kaggle checkboxes + “What’s pending” | [`GROUP_STATUS.md`](GROUP_STATUS.md) |
| 3 | `kaggle_score` column for that run | `logs/experiments/experiment_log.csv` |
| 4 | Add a row | `logs/experiments/performance_over_time.md` |
| 5 | Screenshot of Submissions page | `kaggle_submissions/evidence/<name>.png` |

Full walkthrough: [`kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md`](kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md)

### Score log (fill when Kaggle returns a number)

| # | Folder submitted | Built by | Submitted by | Date | Kaggle score | Public LB | Evidence | Updated GROUP_STATUS? | Logged in CSV? |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `phase1_baseline/` | Sneha | Ritika | Oct 27 | 0.12 | best on LB | `evidence/kaggle_submissions_all_nov4.webp` | ☑ | ☑ |
| 2 | `phase2_prompting_v1/` | Sneha | Ritika | Oct 28 | 0.06 | did not replace 0.12 | `evidence/kaggle_submissions_all_nov4.webp` | ☑ | ☑ |
| 3 | `phase2_fast_v1/` | Sneha | Sneha | Oct 29–30 | 0.12 | tied baseline (ref 57789284) | `evidence/kaggle_submissions_all_nov4.webp` | ☑ | ☑ |
| 4 | `phase2_fast_v2/` | Sneha | Sneha | Oct 30 | 0.08 | 15-call cap too tight (ref 57823607) | `evidence/kaggle_submissions_all_nov4.webp` | ☑ | ☑ |
| 5 | `phase2_fast_v3/` | Sneha | Sneha | Oct 31 | **0.13** | new LB best (ref 57859685; scored Nov 2) | `evidence/kaggle_submissions_all_nov4.webp` | ☑ | ☑ |
| 6 | `phase2_fast_v4/` | Sneha | Sneha | Nov 2 | **0.13** | tied v3 (scored Nov 3) | `evidence/kaggle_submissions_all_nov4.webp` | ☑ | ☑ |
| 7 | `phase2_fast_v5/` | Sneha + Ritika | Ritika | pending | — | Sneha built; Ritika running + may modify | — | ☐ | ☐ |
| 8 | `phase2_retrieval_v2/` | Sneha | Sneha | Nov 5–6 | **0.12** | ref 58038995; no lift vs fast 0.13; 58015858 errored | — | ☑ | ☑ |

---

## 0.2 Read this to avoid confusion

| Topic | Truth |
|---|---|
| What Kaggle scores | A **zip** of agent configs — **not** predictions / CSV |
| What we keep in git | **Folders** under `kaggle_submissions/phase*/` — **do not commit `.zip` files** |
| Phase 1 vs Phase 2 | Folder name starts with `phase1_` or `phase2_` |
| Where to edit agents | **`kaggle_submissions/phase*/`** (source of truth). `experiments/` = budgets + LoRA extras only |
| Do I need `data/raw/`? | **Yes for local work** (required team download — §2.4). Not needed on a machine that only zips/uploads |
| Snapshots (~21 GB) | **Always skip**; selective download ~880MB is enough |
| 1 submit / day | Plan who uploads which folder which day |
| Live checklist | Always update [`GROUP_STATUS.md`](GROUP_STATUS.md) after a score |

---

## 1.0 Prerequisites

1. Python **3.10+** and `pip`
2. Git
3. Kaggle account with API access (`kaggle` CLI after `pip install`)
4. Optional: Jupyter for [`notebooks/group4_gemma4_agent.ipynb`](notebooks/group4_gemma4_agent.ipynb)

---

## 2.0 First-time setup (new teammate)

Run from repo root. Copy/paste in order.

### 2.1 Clone + venv + deps

```bash
git clone https://github.com/RitikaMNeema/data266-gemma4-agent.git
cd data266-gemma4-agent
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2.2 Kaggle auth + rules

```bash
python3 -m kaggle auth login
```

Then accept rules in the browser (required or submit returns **403**):  
https://www.kaggle.com/competitions/gemma-4-developer-agent/rules

### 2.3 Notebooks

There are **two notebooks** — do not add more:

| Notebook | Purpose |
|---|---|
| [`group4_gemma4_agent.ipynb`](notebooks/group4_gemma4_agent.ipynb) | Bible — exploration, phase notes, data analysis. Phases are markdown headers (`## Phase 1`, `## Phase 2`, …). |
| [`group4_kaggle_5task_dryrun.ipynb`](notebooks/group4_kaggle_5task_dryrun.ipynb) | **Dry-run template** — use this every time you test an agent on Kaggle. |

**Golden rule for dry-run notebook:**
1. Upload to Kaggle (or open existing version)
2. **Change Cell 1 only** — set `SUBMISSION = 'your_agent_folder'` (e.g. `phase2_fast_v5`)
3. Set accelerator: GPU L4 x4 · Internet: Off
4. Run All → check results
5. Save Kaggle version → share URL as evidence

Each team member uses the **same notebook** for all their agents. No per-agent notebooks.

```bash
jupyter notebook notebooks/group4_gemma4_agent.ipynb
```

### 2.4 Competition data — **required (team)**

| | Size | Notes |
|---|---|---|
| **Full Kaggle dataset** | **~20–21 GB** | Includes `snapshots/` |
| **Selective download (team standard)** | **~880 MB** | **Required** for local work → `data/raw/` (gitignored) |

**Selective set:** `tasks.jsonl`, graphs, embeddings, wheels, sample_submission.  
**Skip:** `snapshots/` (~20 GB).

Use notebook **Phase 1 / Step 0** after Kaggle auth (§2.2):

```bash
mkdir -p data/raw
jupyter notebook notebooks/group4_gemma4_agent.ipynb   # run Step 0 download cells
```

Without this data the team cannot explore tasks or run local validation.  
Zip/upload alone does not need `data/raw/` on that machine — **local work does.**

### 2.5 Daily workflow (local)

| Step | What to do |
|---|---|
| 1 | `git pull` · activate `.venv` |
| 2 | Edit agent under `kaggle_submissions/phase1_baseline/` or `kaggle_submissions/phase2_*/` |
| 3 | Optional: try a budget yaml from `experiments/budgets/` |
| 4 | Log the change in `logs/experiments/experiment_log.csv` |
| 5 | When ready: **zip folder → Kaggle submit** (next section) |

---

## 3.0 Zip and submit to Kaggle (detail)

**Canonical tables + score log:** [§0.1 Kaggle](#01-kaggle--team-submit--update-status) (right after Architecture).  
**Step-by-step:** [`kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md`](kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md)

### What must be inside the zip

```text
agent.yaml              # REQUIRED at archive root
prompts/
configs/
eval_config.yaml
sub_agents/             # optional (multi-agent)
adapters/               # optional LoRA
```

---

## 4.0 Current status

| Phase | Local work | Status | What's pending |
|---|---|---|---|
| 0 Proposal | Abstract + PDFs | ✅ Done | — |
| 1 Setup + baseline | Notes, data, split, `phase1_baseline/` | ✅ Scored 0.12 | Evidence screenshot ✅ |
| 2 Experiments | Prompting 0.06; fast 0.12/0.08; v3=v4=**0.13** | 🟡 Need lift above 0.13 | Fix 14371 / new lever before next submit |
| 3 Merge + analysis | — | 🔜 Nov 16–25 | After scores exist |
| 4–5 Report + present | Outline only | 🔜 Later | Fill `reports/report.md` |

Folder map: [`kaggle_submissions/README.md`](kaggle_submissions/README.md) · full tree under [Architecture → Repository structure](#repository-structure)

---

## 5.0 Timeline

| Phase | Window | Deliverable |
|---|---|---|
| 0 — Proposal | Done | Abstract submitted |
| 1 — Setup + baseline | Oct 26 – Nov 1 | `phase1_baseline/` + first Kaggle score |
| 2 — Experiments | Nov 2 – Nov 15 | Fast through v4 = **0.13**. Next: v5/retrieval/multi only if dry-run beats 0.13. |
| 3 — Merge + analysis | Nov 16 – Nov 25 | Best combo; failed approach |
| 4 — Final package | Nov 26 – Dec 2 | Final submit; fill report |
| 5 — Presentation | Early Dec | Slides + peer reviews |

---

## 6.0 Troubleshooting

| Problem | Fix |
|---|---|
| Submit returns **403** / Forbidden | Accept competition **Rules** in browser; re-login `kaggle auth login` |
| “Where is the zip?” | There is none in git — zip a `kaggle_submissions/phase*/` folder locally (§0.1) |
| Huge download | Skip `snapshots/`; use selective / notebook download (~880MB) — **required**, see §2.4 |
| Unsure what to edit | Phase folders under `kaggle_submissions/`; extras only in `experiments/budgets` + `experiments/lora` |
| Score not recorded for course | Screenshot + CSV + `GROUP_STATUS.md` the same day |

---

## 7.0 Reference docs

| Document | Path |
|---|---|
| Course brief | [`reference_docs/DATA_266_Group_Project_Fall_2026.pdf`](reference_docs/DATA_266_Group_Project_Fall_2026.pdf) |
| Proposal | [`reference_docs/proposal/DATA266_Project_Proposal.pdf`](reference_docs/proposal/DATA266_Project_Proposal.pdf) |
| Competition notes | [`reference_docs/competition_notes.md`](reference_docs/competition_notes.md) |
| Architecture diagram | [`reference_docs/architecture.svg`](reference_docs/architecture.svg) |
| Phase 2 research | [`reference_docs/phase2_research_brief.md`](reference_docs/phase2_research_brief.md) |
| Submit folders | [`kaggle_submissions/README.md`](kaggle_submissions/README.md) |
| How to zip + upload | [`kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md`](kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md) |
| Master status | [`GROUP_STATUS.md`](GROUP_STATUS.md) |
| Final report | [`reports/report.md`](reports/report.md) |

---

Follow Kaggle competition rules for code sharing.
