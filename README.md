# Gemma 4 Developer Agent

**DATA 266 · Generative AI · Fall 2026 · Group 4**  
Kaggle: [Google — The Gemma 4 Developer Agent](https://www.kaggle.com/competitions/gemma-4-developer-agent) · Repo: [data266-gemma4-agent](https://github.com/RitikaMNeema/data266-gemma4-agent)

We build an **autonomous software-engineering agent** on **Gemma 4** with the **Google Agent Development Kit (ADK)**. Given a GitHub-style issue and a frozen Python repo, the agent localizes the bug, edits code with harness tools, and submits a patch that must pass tests (SWE-bench-style % resolve).

| Metric | Public data | Score window | Submit limit | Course weight |
|---|---|---|---|---|
| % issues resolved (PASS/FAIL) | 129 tasks (FastAPI, Requests, Rich, HTTPX) | ~12 hours total | 1 / day | 35 marks (G.1–G.6) |

---

## Status — what is done

| Deliverable | Status | Where |
|---|---|---|
| Proposal | Done | `docs/proposal/` |
| Competition notes + research brief | Done | `docs/competition/` |
| Local data (selective ~880MB) + 97/32 split | Done | `data/splits/local_split.json` · `data/raw/` (gitignored) |
| Phase 1–2 agents + packaged zips | Done | `agent/` · `experiments/` · see [Kaggle](#kaggle--submit--log-scores) |
| **Kaggle scores** | **None yet — baseline by Nov 1** | table below |
| Experiment logs + failed approach | Done | `logs/experiments/` |
| Final report body | Outline only | [`reports/report.md`](reports/report.md) |
| Phases 3–5 | Not started | [`GROUP_STATUS.md`](GROUP_STATUS.md) |

Live checkboxes: [`GROUP_STATUS.md`](GROUP_STATUS.md) · Phase plan: [`PROJECT_PLAN.md`](PROJECT_PLAN.md)

---

## Kaggle — submit + log scores

This competition scores an **agent zip** (not a CSV). Anyone on the team can submit. **1 upload per day.** After Kaggle returns a score, update the repo so everyone sees it.

### Where to go

| Step | Action | Link / path |
|---|---|---|
| 1 | Open competition | https://www.kaggle.com/competitions/gemma-4-developer-agent |
| 2 | Accept Rules (required or submit returns 403) | https://www.kaggle.com/competitions/gemma-4-developer-agent/rules |
| 3 | Join / confirm Kaggle team | Competition → Team |
| 4 | Submit → upload a zip from the table below | Competition → Submit Predictions (upload zip) |
| 5 | Wait for score on Submissions page | Competition → Submissions |
| 6 | Update repo (same day) | fill **Score log** + files in “After you get a score” |

CLI alternative (same zip path):

```bash
python3 -m kaggle competitions submit -c gemma-4-developer-agent \
  -f submissions/dist/<ZIP_NAME> \
  -m "<short message from table>"
```

Detailed baseline walkthrough: [`submissions/HOW_TO_SUBMIT_BASELINE.md`](submissions/HOW_TO_SUBMIT_BASELINE.md)

### Which zip to upload

All zips live in `submissions/dist/`. Upload **one per day**, in this order unless the team agrees otherwise.

| Order | When | Zip file | What it is | Suggested message |
|---|---|---|---|---|
| 1 | **By Nov 1** (baseline) | `submission.zip` | Phase 1 minimal agent | `Group4 Phase1 baseline` |
| 2 | Phase 2 week | `submission_prompting_v1.zip` | Plan–act–verify prompting | `Group4 Phase2 prompting_v1` |
| 3 | Phase 2 week | `submission_retrieval_v1.zip` | + graph retrieval tools | `Group4 Phase2 retrieval_v1` |
| 4 | Phase 2 week | `submission_multagent_v1.zip` | Analyzer + coder | `Group4 Phase2 multagent_v1` |
| 5 | Optional / later | `submission_phase2_candidate.zip` | Local Phase 2 candidate | `Group4 Phase2 candidate` |

You do **not** need `data/raw/` on disk just to submit. Rebuild a zip only if the matching `agent/` or `experiments/` source changed.

### Score log — fill when Kaggle returns a number

| # | Zip | Who submitted | Date | Kaggle score | Public LB (optional) | Evidence file | Logged in CSV? |
|---|---|---|---|---|---|---|---|
| 1 | `submission.zip` | | | | | `submissions/evidence/phase1_baseline.png` | ☐ |
| 2 | `submission_prompting_v1.zip` | | | | | `submissions/evidence/phase2_prompting_v1.png` | ☐ |
| 3 | `submission_retrieval_v1.zip` | | | | | `submissions/evidence/phase2_retrieval_v1.png` | ☐ |
| 4 | `submission_multagent_v1.zip` | | | | | `submissions/evidence/phase2_multagent_v1.png` | ☐ |
| 5 | `submission_phase2_candidate.zip` | | | | | `submissions/evidence/phase2_candidate.png` | ☐ |

### After you get a score — update these

| Update | File | What to write |
|---|---|---|
| Score log (this README) | table above | Who / date / score / LB |
| Experiment CSV | `logs/experiments/experiment_log.csv` | `kaggle_score` column for that `run_id` |
| Calendar | `submissions/evidence/submission_calendar.md` | Same row filled |
| Performance over time | `logs/experiments/performance_over_time.md` | Add a row |
| Screenshot | `submissions/evidence/` | Save Submissions-page screenshot |
| Status checkboxes | `GROUP_STATUS.md` | Mark submit + score items `[x]` |

Full planned calendar (same rows): [`submissions/evidence/submission_calendar.md`](submissions/evidence/submission_calendar.md)

### Zip layout (what Kaggle expects)

```text
submission.zip
├── agent.yaml              # REQUIRED at archive root
├── prompts/
├── configs/
├── eval_config.yaml
├── skills/                 # optional
├── sub_agents/             # optional
└── adapters/               # optional LoRA
```

---

## Where to find what

| I need… | Go here |
|---|---|
| Submit to Kaggle / log a score | [Kaggle section](#kaggle--submit--log-scores) |
| One notebook (all phases) | [`notebooks/group4_gemma4_agent.ipynb`](notebooks/group4_gemma4_agent.ipynb) |
| Baseline agent source | `agent/baseline/` |
| Experiment tracks | `experiments/prompting/` · `retrieval/` · `tools/` · `lora/` |
| Packaged zips | `submissions/dist/` |
| Scores / failed approach / comparisons | `logs/experiments/` |
| Architecture diagram | [`docs/competition/architecture.svg`](docs/competition/architecture.svg) |
| Competition cheat-sheet (image) | [`docs/competition/technical_details.png`](docs/competition/technical_details.png) |
| Competition notes | [`docs/competition/competition_notes.md`](docs/competition/competition_notes.md) |
| Final report (fill in Phase 4) | [`reports/report.md`](reports/report.md) |
| Who owns what / checkboxes | [`GROUP_STATUS.md`](GROUP_STATUS.md) |

---

## Team setup (clone → run)

```bash
git clone https://github.com/RitikaMNeema/data266-gemma4-agent.git
cd data266-gemma4-agent
python3 -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python3 -m kaggle auth login
```

Accept rules: https://www.kaggle.com/competitions/gemma-4-developer-agent/rules

```bash
jupyter notebook notebooks/group4_gemma4_agent.ipynb
```

Phases are markdown headers inside that single notebook (`## Phase 1`, `## Phase 2`, …) — no `phase1/` folders.

**Optional data (~880MB):** use notebook cells into `data/raw/` (gitignored). Skip `snapshots/` (~21GB). Not required for Kaggle upload.

**To submit:** use the [Kaggle section](#kaggle--submit--log-scores) — do not dig for zip paths elsewhere.

---

## Architecture

One ADK design for the whole project. Phases only fill pieces in — we do not redesign later.

![Architecture — Analyzer + Coder ADK agent scored by Kaggle harness](docs/competition/architecture.svg)

```text
 INPUT                         submission.zip (Google ADK)              HARNESS TOOLS
 ┌──────────────────┐         ┌─────────────────────────────────┐     ┌────────────────────────────┐
 │ Issue            │         │  ANALYZER (read-only)           │     │ read / run / status        │
 │ /workspace repo  │ ──────► │    localize · root cause · plan │────►│ edit / write / submit_patch│
 │ graphs+embed     │         │            │ plan only          │     │ graph: neighbors/similar/  │
 └──────────────────┘         │            ▼                    │     │        subgraph            │
                              │  CODER (Gemma 4 31B)            │     └────────────────────────────┘
                              │    edit · verify · submit_patch │
                              └─────────────────┬───────────────┘
                                                │
                    ┌───────────────────────────▼───────────────────────────┐
                    │              KAGGLE HARNESS (two phases)               │
                    │  Phase A: agent run → git patch (~5 min / ~24–28 calls)│
                    │  Phase B: fresh checkout → apply patch → pytest        │
                    │  SCORE = % issues PASS                                 │
                    └────────────────────────────────────────────────────────┘
```

Competition text cheat-sheet (not the architecture): [`docs/competition/technical_details.png`](docs/competition/technical_details.png)

### Fixed design rules

| Rule | Detail |
|---|---|
| Model | `gemma-4-31b-it-qat-w4a16-ct` on every agent / sub-agent |
| Analyzer | Read-only — no `edit_file` / `write_file` / `submit_patch` |
| Coder | Owns edits + `submit_patch` |
| Workflow | localize → reproduce → minimal patch → short verify → submit |
| Retrieval | Graph + embedding tools (not Wikipedia RAG) |
| Budget | ~5 min/task, ~24–28 tool calls; one knob per experiment |
| Scoring | Two-phase harness: produce patch, then **fresh** pytest (never edit tests) |
| LoRA | Optional, only after prompting + tools plateau |
| Logging | Every run → `logs/experiments/experiment_log.csv` |

### How phases map onto this architecture

| Phase | Implements |
|---|---|
| **1** | Coder + core tools + simple prompt + baseline zip *(local done)* |
| **2.1–2.2** | Plan–act–verify prompts + production budgets |
| **2.3** | Graph retrieval tools |
| **2.4** | Analyzer + coder split |
| **2.5** | Optional LoRA / skills |
| **3** | Merge best config; failed-approach write-up |
| **4–5** | Final zip, report, presentation |

Local split: **97 train / 32 val**, seed 42 → `data/splits/local_split.json`

---

## What we have built so far

| Phase | Source | Notes |
|---|---|---|
| 1 Baseline | `agent/baseline/` | Minimal prompt + core tools |
| 2 Prompting | `experiments/prompting/` | Plan–act–verify |
| 2 Retrieval | `experiments/retrieval/` | Graph tools enabled |
| 2 Multi-agent | `experiments/tools/` | Read-only analyzer + coder |
| 2 LoRA | `experiments/lora/` | Scaffold only (no weights) |

Uploadable packages and score tracking live in **[Kaggle — submit + log scores](#kaggle--submit--log-scores)**.  
Strategy write-up: [`logs/experiments/strategy_comparison.md`](logs/experiments/strategy_comparison.md)

---

## Repository map

```text
data266-gemma4-agent/
├── README.md                 ← status + Kaggle score log
├── GROUP_STATUS.md           ← live checkboxes + changelog
├── PROJECT_PLAN.md
├── requirements.txt
├── agent/baseline/
├── notebooks/group4_gemma4_agent.ipynb
├── experiments/              ← prompting | retrieval | tools | lora
├── evaluation/
├── data/raw/                 ← LOCAL ONLY (gitignored)
├── data/splits/local_split.json
├── logs/experiments/         ← CSV + analysis (update after Kaggle score)
├── submissions/
│   ├── dist/                 ← zips to upload (see Kaggle section)
│   ├── evidence/             ← screenshots + calendar
│   └── HOW_TO_SUBMIT_BASELINE.md
├── docs/competition/
├── docs/proposal/
└── reports/report.md
```

---

## Timeline

| Phase | Window | Deliverable | Status |
|---|---|---|---|
| 0 Proposal | — | Abstract | Done |
| 1 Setup + baseline | Oct 26 – Nov 1 | Baseline zip + **first Kaggle score** | Local done; score pending |
| 2 Experiments | Nov 2 – Nov 15 | ≥2 strategies; weekly submits | Local done; Kaggle deferred |
| 3 Merge + analysis | Nov 16 – Nov 25 | Best combo; failed approach | Pending |
| 4 Final package | Nov 26 – Dec 2 | Final submit; fill `reports/report.md` | Pending |
| 5 Presentation | Early Dec | Slides + peer reviews | Pending |

---

## Document index

| Document | Path |
|---|---|
| Course brief (PDF) | `docs/competition/DATA_266_Group_Project_Fall_2026.pdf` |
| Proposal (PDF) | `docs/proposal/DATA266_Project_Proposal.pdf` |
| Competition notes | `docs/competition/competition_notes.md` |
| Architecture diagram | `docs/competition/architecture.svg` |
| Technical cheat-sheet | `docs/competition/technical_details.png` |
| Phase 2 research brief | `docs/competition/phase2_research_brief.md` |
| How to submit baseline | `submissions/HOW_TO_SUBMIT_BASELINE.md` |
| Submission calendar | `submissions/evidence/submission_calendar.md` |
| Phase 2 local packages | `submissions/PHASE2_LOCAL_PACKAGES.md` |
| Master status | [`GROUP_STATUS.md`](GROUP_STATUS.md) |
| Project plan | [`PROJECT_PLAN.md`](PROJECT_PLAN.md) |
| Final report | [`reports/report.md`](reports/report.md) |

---

Follow Kaggle competition rules for code sharing. This repo is for Group 4 coursework unless the instructor or competition requires otherwise.
