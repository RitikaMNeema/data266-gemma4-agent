# Gemma 4 Developer Agent

**DATA 266 · Generative AI · Fall 2026 · Group 4**  
Kaggle: [Google — The Gemma 4 Developer Agent](https://www.kaggle.com/competitions/gemma-4-developer-agent) · Repo: [data266-gemma4-agent](https://github.com/RitikaMNeema/data266-gemma4-agent)

We build an **autonomous software-engineering agent** on **Gemma 4** with the **Google Agent Development Kit (ADK)**. Given a GitHub-style issue and a frozen Python repo, the agent localizes the bug, edits code with harness tools, and submits a patch that must pass tests (SWE-bench-style % resolve).

| Metric | Public data | Score window | Submit limit | Course weight |
|---|---|---|---|---|
| % issues resolved (PASS/FAIL) | 129 tasks (FastAPI, Requests, Rich, HTTPX) | ~12 hours total | 1 / day | 35 marks (G.1–G.6) |

---

## Status — Phase 1 & 2 local done; Kaggle pending

| Phase | Local work | Status | What's pending |
|---|---|---|---|
| **0** Proposal | Abstract + PDFs | 🟢 Done | — |
| **1** Setup + baseline | Notes, data, split, `agent/baseline/`, `submissions/phase1_baseline/` | 🟢 Local done | **Kaggle baseline submit + score (by Nov 1)** |
| **2** Experiments | Prompting / retrieval / multi-agent folders + budgets / LoRA scaffold / failed approach | 🟢 Local done | **Weekly Kaggle submits + scores** |
| **3–5** Merge, report, present | Not started | ⚪ Pending | After Kaggle scores exist |

### Phase 1 subtasks

| Subtask | Status | What's pending |
|---|---|---|
| Competition notes + research | Done | — |
| Data + 97/32 split | Done | — |
| Baseline agent + `submissions/phase1_baseline/` | Done | — |
| **Kaggle baseline upload** | Pending | Zip that folder → upload → log score |

### Phase 2 subtasks

| Subtask | Status | What's pending |
|---|---|---|
| 2.1 `submissions/phase2_prompting_v1/` | Done | — |
| 2.2 Budgets + failed 8m write-up | Done | — |
| 2.3 `submissions/phase2_retrieval_v1/` | Done | — |
| 2.4 `submissions/phase2_multagent_v1/` | Done | — |
| 2.5 LoRA scaffold | Done | Weights only if needed later |
| **2.7 Kaggle weekly uploads** | Pending | Zip each phase2 folder (1/day) + screenshots |

Full checkboxes: [`GROUP_STATUS.md`](GROUP_STATUS.md) · Plan: [`PROJECT_PLAN.md`](PROJECT_PLAN.md)

---

## Kaggle — submit + log scores

Kaggle wants a **zip**, but we **do not commit zips**. Anyone can zip a phase folder and upload. **1 submit per day.**

Full steps: [`submissions/HOW_TO_SUBMIT_BASELINE.md`](submissions/HOW_TO_SUBMIT_BASELINE.md)

### Which folder → zip → upload

| Order | Phase | Folder | Suggested zip name | Message |
|---|---|---|---|---|
| 1 | **Phase 1** (by Nov 1) | `submissions/phase1_baseline/` | `phase1_baseline.zip` | `Group4 Phase1 baseline` |
| 2 | Phase 2 | `submissions/phase2_prompting_v1/` | `phase2_prompting_v1.zip` | `Group4 Phase2 prompting_v1` |
| 3 | Phase 2 | `submissions/phase2_retrieval_v1/` | `phase2_retrieval_v1.zip` | `Group4 Phase2 retrieval_v1` |
| 4 | Phase 2 | `submissions/phase2_multagent_v1/` | `phase2_multagent_v1.zip` | `Group4 Phase2 multagent_v1` |

```bash
cd submissions/phase1_baseline
zip -r ../phase1_baseline.zip . -x '*.gitkeep' -x '.DS_Store'
python3 -m kaggle competitions submit -c gemma-4-developer-agent \
  -f ../phase1_baseline.zip -m "Group4 Phase1 baseline"
```

Accept rules first: https://www.kaggle.com/competitions/gemma-4-developer-agent/rules  
No `data/raw/` needed to submit.

### Score log — fill when Kaggle returns a number

| # | Folder zipped | Who | Date | Kaggle score | Public LB | Evidence file | Logged in CSV? |
|---|---|---|---|---|---|---|---|
| 1 | `phase1_baseline/` | | | | | `submissions/evidence/phase1_baseline.png` | ☐ |
| 2 | `phase2_prompting_v1/` | | | | | `submissions/evidence/phase2_prompting_v1.png` | ☐ |
| 3 | `phase2_retrieval_v1/` | | | | | `submissions/evidence/phase2_retrieval_v1.png` | ☐ |
| 4 | `phase2_multagent_v1/` | | | | | `submissions/evidence/phase2_multagent_v1.png` | ☐ |

### After you get a score — update these

| Update | File | What to write |
|---|---|---|
| Score log (this README) | table above | Who / date / score / LB |
| Experiment CSV | `logs/experiments/experiment_log.csv` | `kaggle_score` column for that `run_id` |
| Performance over time | `logs/experiments/performance_over_time.md` | Add a row |
| Screenshot | `submissions/evidence/` | Submissions-page PNG |
| Status checkboxes | `GROUP_STATUS.md` | Mark submit + score items `[x]` |

### What Kaggle expects inside the zip

```text
agent.yaml              # REQUIRED at archive root
prompts/
configs/
eval_config.yaml
sub_agents/             # optional (multi-agent)
adapters/               # optional LoRA
```

### `submissions/` — what to keep

| Path | Keep? | What goes here |
|---|---|---|
| `phase1_baseline/` | **Yes** | Phase 1 — zip this for baseline |
| `phase2_prompting_v1/` | **Yes** | Phase 2 prompting |
| `phase2_retrieval_v1/` | **Yes** | Phase 2 retrieval |
| `phase2_multagent_v1/` | **Yes** | Phase 2 analyzer + coder |
| `HOW_TO_SUBMIT_BASELINE.md` | **Yes** | Zip + upload steps |
| `evidence/` | **Yes** | Score screenshots only (later) |
| `*.zip` | **No** | Build locally; do not commit |

Score numbers: README table + `logs/experiments/experiment_log.csv`.

---

## Where to find what

| I need… | Go here |
|---|---|
| Submit to Kaggle / log a score | [Kaggle section](#kaggle--submit--log-scores) |
| One notebook (all phases) | [`notebooks/group4_gemma4_agent.ipynb`](notebooks/group4_gemma4_agent.ipynb) |
| Baseline agent source | `agent/baseline/` |
| Experiment tracks | `experiments/prompting/` · `retrieval/` · `tools/` · `lora/` |
| Ready-to-zip agents | `submissions/phase1_baseline/` · `phase2_*` |
| What to keep under `submissions/` | [table above](#submissions--what-to-keep) · [`evidence/README.md`](submissions/evidence/README.md) |
| Scores / failed approach / comparisons | `logs/experiments/` |
| Architecture diagram | [`docs/architecture.svg`](docs/architecture.svg) |
| Competition cheat-sheet (image) | [`docs/technical_details.png`](docs/technical_details.png) |
| Competition notes | [`docs/competition_notes.md`](docs/competition_notes.md) |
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

![Architecture — Analyzer + Coder ADK agent scored by Kaggle harness](docs/architecture.svg)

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

Competition text cheat-sheet (not the architecture): [`docs/technical_details.png`](docs/technical_details.png)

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
├── agent/baseline/           ← Phase 1 agent source (keep)
├── notebooks/group4_gemma4_agent.ipynb
├── experiments/              ← prompting | retrieval | tools | lora
├── data/raw/                 ← LOCAL ONLY (gitignored)
├── data/splits/local_split.json
├── logs/experiments/         ← CSV + analysis (update after Kaggle score)
├── submissions/
│   ├── phase1_baseline/      ← Phase 1 — zip & upload
│   ├── phase2_prompting_v1/  ← Phase 2
│   ├── phase2_retrieval_v1/
│   ├── phase2_multagent_v1/
│   ├── evidence/             ← score screenshots (later)
│   └── HOW_TO_SUBMIT_BASELINE.md
├── docs/                     ← flat notes, PDFs, architecture.svg
│   └── proposal/
└── reports/report.md
```

---

## Timeline

| Phase | Window | Deliverable | Status | What's pending |
|---|---|---|---|---|
| 0 Proposal | — | Abstract | Done | — |
| 1 Setup + baseline | Oct 26 – Nov 1 | Baseline zip + first Kaggle score | Local done | **Kaggle baseline submit** |
| 2 Experiments | Nov 2 – Nov 15 | ≥2 strategies; weekly submits | Local done | **Weekly Kaggle submits** |
| 3 Merge + analysis | Nov 16 – Nov 25 | Best combo; failed approach | Pending | After scores |
| 4 Final package | Nov 26 – Dec 2 | Final submit; fill `reports/report.md` | Pending | After merge |
| 5 Presentation | Early Dec | Slides + peer reviews | Pending | — |

---

## Document index

| Document | Path |
|---|---|
| Course brief (PDF) | `docs/DATA_266_Group_Project_Fall_2026.pdf` |
| Proposal (PDF) | `docs/proposal/DATA266_Project_Proposal.pdf` |
| Competition notes | `docs/competition_notes.md` |
| Architecture diagram | `docs/architecture.svg` |
| Technical cheat-sheet | `docs/technical_details.png` |
| Phase 2 research brief | `docs/phase2_research_brief.md` |
| Submit folders map | [`submissions/README.md`](submissions/README.md) |
| How to zip + upload | [`submissions/HOW_TO_SUBMIT_BASELINE.md`](submissions/HOW_TO_SUBMIT_BASELINE.md) |
| Master status | [`GROUP_STATUS.md`](GROUP_STATUS.md) |
| Project plan | [`PROJECT_PLAN.md`](PROJECT_PLAN.md) |
| Final report | [`reports/report.md`](reports/report.md) |

---

Follow Kaggle competition rules for code sharing. This repo is for Group 4 coursework unless the instructor or competition requires otherwise.
