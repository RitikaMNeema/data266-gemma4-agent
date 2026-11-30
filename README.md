# Gemma 4 Developer Agent

**DATA 266 · Generative AI · Fall 2026 · San José State University**  
Kaggle: [Google — The Gemma 4 Developer Agent](https://www.kaggle.com/competitions/gemma-4-developer-agent) · Repo: [data266-gemma4-agent](https://github.com/RitikaMNeema/data266-gemma4-agent)

Autonomous software-engineering agent on **Gemma 4** (Google ADK). Given a GitHub-style issue and a frozen Python repo, the agent localizes the bug, edits with harness tools, and submits a patch that must pass hidden tests (SWE-bench-style % resolve).

| | |
|---|---|
| **Metric** | % of issues resolved (PASS / FAIL after hidden pytest) |
| **Model** | `gemma-4-31b-it-qat-w4a16-ct` (required) |
| **Submit artifact** | Zip of an agent folder (`agent.yaml` at zip root) — **not** a CSV |
| **Budget** | ~12 hours total · **1 Kaggle submit / day** per Kaggle account |
| **Public data** | 129 tasks (FastAPI, Requests, Rich, HTTPX) |
| **Course** | 35 marks (G.1–G.6) · baseline by **Nov 1** · final by **Dec 2** |

**Live status / scores:** [`GROUP_STATUS.md`](GROUP_STATUS.md) · **Experiment log:** [`logs/experiments/experiment_log.csv`](logs/experiments/experiment_log.csv) · **Report:** [`reports/report.md`](reports/report.md) · **Plan:** [`PROJECT_PLAN.md`](PROJECT_PLAN.md)

> **Team data download:** selective ~**880 MB** → `data/raw/` (skip `snapshots/` ~21 GB). See [§2.4](#24-competition-data--required-team).

---

## 0.0 Architecture

One architecture for the whole project. Phases only implement pieces of it — we do not redesign later.

![Architecture — Analyzer + Coder ADK agent scored by Kaggle harness](reference_docs/architecture.svg)

![Project workflow — Gemma 4 Developer Agent competition pipeline](reports/architecture_diagram.webp)

Member architecture table: [`logs/experiments/member_architectures.md`](logs/experiments/member_architectures.md).

### Repository structure

```text
data266-gemma4-agent/
├── GROUP_STATUS.md              ← live scores (update after every Kaggle score)
├── PROJECT_PLAN.md
├── README.md
├── agent/
│   ├── baseline/                ← Phase 1 mirror
│   └── merged/                  ← Phase 3 merge (= budgetfit_v10; zip for final seat)
├── experiments/                 ← extras only (budgets/, lora/, naga_evaluation/)
├── notebooks/
│   ├── group4_gemma4_agent.ipynb
│   └── group4_kaggle_5task_dryrun.ipynb   ← canonical dry-run (Cell 1 only)
├── kaggle_submissions/          ← zip these folders for Kaggle (never commit *.zip)
│   ├── phase1_baseline/
│   ├── phase2_*/                ← experiments + member architectures
│   ├── evidence/                ← screenshots + EVIDENCE_TODO.md
│   └── HOW_TO_SUBMIT_*.md
├── data/
│   ├── raw/                     ← LOCAL ONLY (~880 MB; gitignored)
│   └── splits/local_split.json  ← 97/32 seed-42
├── logs/experiments/            ← CSV + merge/error/failed/architectures docs
├── reports/report.md            ← course report
├── reference_docs/              ← notes, architecture.svg, proposal PDF
└── scripts/                     ← zip / validate helpers
```

Folder map: [`kaggle_submissions/README.md`](kaggle_submissions/README.md)

### Design rules

| Rule | Detail |
|---|---|
| Model | Same Gemma 4 QAT model on every agent / sub-agent |
| Analyzer | Read-only — no `edit_file` / `write_file` / `submit_patch` |
| Coder | Owns edits + `submit_patch` |
| Budget | ~5–6 min/task · ~24–30 tool calls |
| Logging | Every meaningful run → `logs/experiments/experiment_log.csv` (`owner` column) |

Local split: **97 train / 32 val**, seed 42 → [`data/splits/local_split.json`](data/splits/local_split.json)

---

## 0.1 Kaggle submit (team)

**Limit:** 1 submit / day · artifact = **zip** (not CSV)  
Competition: https://www.kaggle.com/competitions/gemma-4-developer-agent  
Rules: https://www.kaggle.com/competitions/gemma-4-developer-agent/rules  

### One course team, two Kaggle accounts (platform cap)

**DATA 266 Group 4 is one course team** (8 members): shared repo, report, merge decision, and architectures.

Kaggle allows **at most 5 members per competition team**, so we **cannot** put all 8 on one Kaggle team. We therefore use **two Kaggle teams, split equally (4 + 4)** — only to satisfy that platform limit:

| Kaggle team | Members (4 each) |
|---|---|
| **Data266-group4-A** | Ritika Mukesh Neema, Sneha Singh, Naga Sai Haritha Gottumukkala, Centhurvelan Ramalingam Sakthivel |
| **Data266-group4-B** | Ameya Satish Khond, Prathmesh Mankar, Rajesh Paruchuri, Tejas Nandkishor Sawant |

This is **not** two course teams for grading. Scores below are Group 4 results; each Kaggle account still has its own 1 submit / day.

Zip a folder under `kaggle_submissions/phase*/` with `agent.yaml` at archive root.  
Step-by-step: [`kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md`](kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md)

```bash
cd kaggle_submissions/phase2_fast_v4
zip -r ../phase2_fast_v4.zip agent.yaml eval_config.yaml prompts configs
# rename to submission.zip for Kaggle UI if needed
```

### After a score (same day)

| Update | Where |
|---|---|
| Score + who | [`GROUP_STATUS.md`](GROUP_STATUS.md) |
| Run row (`kaggle_score`) | [`logs/experiments/experiment_log.csv`](logs/experiments/experiment_log.csv) |
| Timeline | [`logs/experiments/performance_over_time.md`](logs/experiments/performance_over_time.md) |
| Evidence checklist + screenshot | [`kaggle_submissions/evidence/EVIDENCE_TODO.md`](kaggle_submissions/evidence/EVIDENCE_TODO.md) + drop image in `kaggle_submissions/evidence/` |

Optional later (not every score): score line in [`reports/report.md`](reports/report.md); architecture row in [`logs/experiments/member_architectures.md`](logs/experiments/member_architectures.md) if that agent’s LB score changed.

Do **not** keep a duplicate score table in this README.

---

## 1.0 Prerequisites

1. Python **3.10+** and `pip`
2. Git
3. Kaggle account + API (`kaggle` CLI)
4. Optional: Jupyter for the notebooks below

---

## 2.0 First-time setup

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

Accept rules (required or submit returns **403**):  
https://www.kaggle.com/competitions/gemma-4-developer-agent/rules

### 2.3 Notebooks (only two)

| Notebook | Purpose |
|---|---|
| [`group4_gemma4_agent.ipynb`](notebooks/group4_gemma4_agent.ipynb) | Exploration / phase notes |
| [`group4_kaggle_5task_dryrun.ipynb`](notebooks/group4_kaggle_5task_dryrun.ipynb) | Dry-run template for any agent |

Dry-run: set `SUBMISSION = 'phase2_your_folder'` in Cell 1 → GPU L4 ×4 · Internet Off → Run All.  
**Do not** add per-agent notebooks. Dry-run ≠ LB (notebook inject does not ship in the zip).

### 2.4 Competition data (required for local work)

| | Size |
|---|---|
| Full dataset | ~20–21 GB (includes `snapshots/`) |
| **Team standard** | **~880 MB** → `data/raw/` (skip `snapshots/`) |

Use notebook Step 0 after auth. Zip/upload alone does not need `data/raw/` on that machine.

### 2.5 Daily workflow

1. `git pull` · activate `.venv`  
2. Edit under `kaggle_submissions/phase*/`  
3. Log in `experiment_log.csv`  
4. Dry-run → zip → Kaggle submit (1/day)  
5. Update `GROUP_STATUS.md` + evidence when the score appears  

---

## 3.0 What’s in the zip

```text
agent.yaml              # REQUIRED at archive root
prompts/
configs/
eval_config.yaml
```

Do not commit `.zip` files (`kaggle_submissions/*.zip` is gitignored).

---

## 4.0 Timeline

| Phase | Window | Deliverable |
|---|---|---|
| 0 — Proposal | Done | Abstract |
| 1 — Baseline | Oct 26 – Nov 1 | First Kaggle score (**0.12**) |
| 2 — Experiments | Nov 2 – Nov 15 | Budget-Fit v9/v10 **0.17**; fast/pipeline **0.13**; LoRA **0.10** |
| 3 — Merge | Nov 16 – Nov 25 | Done. Group 4 best **0.18** (Ameya v3 = v10 files). `agent/merged/` = **v10**. See `merge_decision.md` |
| 4 — Final | Nov 26 – Dec 2 | ≤2 final picks + report |
| 5 — Present | Early Dec | Slides + peer reviews |

Live checklist: [`GROUP_STATUS.md`](GROUP_STATUS.md)

### Naga architecture evidence checkpoint (Nov 25)

Naga's Self-Check and Revert-and-Retry architectures were evaluated against `phase2_fast_v3`. Revert-and-Retry v2 was a negative local result (5/17 versus 9/17; no genuine retry activation). Full run IDs and hashes are maintained in [`EVIDENCE_TODO.md`](kaggle_submissions/evidence/EVIDENCE_TODO.md). Self-Check submission `58966243` and Revert-and-Retry v2 submission `59032229` each scored **0.13** on the official leaderboard; those results remain separate from the local evaluations.


---

## 5.0 Troubleshooting

| Problem | Fix |
|---|---|
| Submit **403** | Accept Rules; `kaggle auth login` |
| No zip in git | Zip a `kaggle_submissions/phase*/` folder locally |
| Huge download | Skip `snapshots/`; selective ~880 MB |
| Score not recorded | Screenshot + CSV + `GROUP_STATUS.md` same day |

---

## 6.0 Key links

| Document | Path |
|---|---|
| Master status | [`GROUP_STATUS.md`](GROUP_STATUS.md) |
| Experiment log | [`logs/experiments/experiment_log.csv`](logs/experiments/experiment_log.csv) |
| Member architectures | [`logs/experiments/member_architectures.md`](logs/experiments/member_architectures.md) |
| Evidence checklist | [`kaggle_submissions/evidence/EVIDENCE_TODO.md`](kaggle_submissions/evidence/EVIDENCE_TODO.md) |
| Submit folders | [`kaggle_submissions/README.md`](kaggle_submissions/README.md) |
| How to zip | [`kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md`](kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md) |
| Report | [`reports/report.md`](reports/report.md) |

Follow Kaggle competition rules for code sharing.
