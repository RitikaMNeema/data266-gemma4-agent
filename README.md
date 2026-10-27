# Gemma 4 Developer Agent — Group 4

> **DATA 266 · Generative AI · Fall 2026 · San José State University**  
> Kaggle Competition: [Google — The Gemma 4 Developer Agent](https://www.kaggle.com/competitions/gemma-4-developer-agent)

---

## At a glance

| | |
|---|---|
| **Task** | Autonomous agent reads a GitHub issue + frozen Python repo → produces a patch that passes hidden tests |
| **Metric** | % of issues resolved (PASS / FAIL after hidden pytest) |
| **Model** | `gemma-4-31b-it-qat-w4a16-ct` (required) |
| **Framework** | Google Agent Development Kit — submit as `submission.zip` |
| **Budget** | ~12 hours total · 1 submission / day |
| **Public data** | 129 tasks — FastAPI, Requests, Rich, HTTPX |
| **Baseline deadline** | November 1, 2026 |
| **Final Kaggle deadline** | December 2, 2026 |
| **Course weight** | 35 marks (G.1 – G.6) |

**Status tracker:** [`GROUP_STATUS.md`](GROUP_STATUS.md) · **Final report:** [`reports/report.md`](reports/report.md)

---

## Current status

| Phase | Status |
|---|---|
| Proposal | ✅ Done |
| Phase 1 — setup, data, split, baseline zip | ✅ Local done |
| Kaggle baseline submit | ⏳ Zip ready — accept rules first, then submit by Nov 1 |
| Phase 2 — experiments (4 tracks) | ✅ Local zips prepared |
| Phase 3 — merge + analysis | 🔜 Nov 16–25 |
| Final report + presentation | 🔜 Nov 26–Early Dec |

---

## Architecture

One architecture for the whole project. Phases only implement parts of it — no redesign later.

```mermaid
flowchart TB
    ISSUE["🐛 Issue + problem statement"]
    REPO["📁 /workspace — frozen repo"]
    GRAPH["🕸️ code_graphs/ + embeddings/"]

    subgraph ZIP["submission.zip  ·  Google ADK"]
        direction TB
        ANALYZER["🔍 Analyzer sub-agent — READ-ONLY
        read_file · run_command · get_status
        search_similar_code · get_code_neighbors · get_code_subgraph
        ──────────────────────────────────────
        returns → location · root-cause · fix plan"]

        CODER["⚙️ Coder agent — Gemma 4 31B QAT
        edit_file · write_file · submit_patch"]

        LORA["🧬 adapters/ LoRA — optional (Phase 2.5)"]

        ANALYZER -->|"agent_tool · fix plan"| CODER
        LORA -.->|adapter| ANALYZER
        LORA -.->|adapter| CODER
    end

    subgraph HARNESS["Harness tools"]
        direction LR
        RET["get_code_neighbors
        search_similar_code
        get_code_subgraph"]
        RONLY["read_file
        run_command
        get_status"]
        WRITE["edit_file
        write_file
        submit_patch"]
    end

    subgraph LIFECYCLE["Scoring lifecycle — two-phase"]
        direction LR
        S1["① Agent run
        12 h budget"] --> S2["② Harness
        fresh-checkout"] --> S3["③ Hidden
        pytest"] --> S4["④ % resolved
        leaderboard"]
    end

    ISSUE --> ANALYZER
    ISSUE --> CODER
    REPO --> CODER
    GRAPH --> RET
    ANALYZER --> RONLY & RET
    CODER --> WRITE & RONLY & RET
    WRITE -->|"git patch"| S1
```

### Design rules (fixed for the project)

| Rule | Detail |
|---|---|
| Model | `gemma-4-31b-it-qat-w4a16-ct` for every agent and sub-agent |
| Workflow | localize → reproduce → minimal patch → short verify → `submit_patch` |
| Analyzer | Read-only — no `edit_file`, `write_file`, or `submit_patch` |
| Retrieval | Graph tools + embeddings (not keyword grep) |
| Budget | ~5 min / task to protect the 12 h total |
| LoRA | Only after prompting + retrieval plateau |
| Logging | Every run → `logs/experiments/experiment_log.csv` |

### Build roadmap

| Phase | What gets built |
|---|---|
| **1** | Coder + core tools + simple prompt + zip *(local done; Kaggle submit by Nov 1)* |
| **2.1** | Full plan–act–verify prompts |
| **2.2** | Budget variants (4 min / 5 min / 8 min) |
| **2.3** | Graph retrieval tools |
| **2.4** | Analyzer + coder multi-agent |
| **2.5** | LoRA scaffold → train after plateau |
| **3** | Merge best config; failed-approach write-up |
| **4** | Final zip + fill `reports/report.md` |
| **5** | Present architecture + results; peer reviews |

**Local split:** 97 train / 32 val · seed 42 · [`data/splits/local_split.json`](data/splits/local_split.json)

---

## Submission format

The scored artifact is `submission.zip` — **not** a prediction CSV.

```
submission.zip
├── agent.yaml              ← REQUIRED at archive root
├── prompts/
│   ├── system.md
│   └── analyzer.md         ← multi-agent only
├── configs/
│   └── sampling.yaml
├── eval_config.yaml        ← per-task budgets (nested under evaluation:)
├── sub_agents/             ← optional
│   └── code_analyzer.yaml
└── adapters/               ← optional LoRA weights
    └── main_lora/
```

Baseline source: `agent/baseline/` · Packaged zip: `submissions/dist/submission.zip`  
How to submit: [`submissions/HOW_TO_SUBMIT_BASELINE.md`](submissions/HOW_TO_SUBMIT_BASELINE.md)

---

## Repository structure

```
data266-gemma4-agent/
│
├── agent/baseline/             Phase 1 — minimal agent config (zip source)
│   ├── agent.yaml
│   ├── prompts/system.md
│   ├── configs/sampling.yaml
│   └── eval_config.yaml
│
├── experiments/                Phase 2 — one folder per track
│   ├── prompting/              2.1 plan–act–verify prompt
│   ├── retrieval/              2.3 graph retrieval tools
│   ├── tools/                  2.4 analyzer + coder multi-agent
│   └── lora/                   2.5 LoRA scaffold + training stub
│
├── notebooks/
│   └── group4_gemma4_agent.ipynb   single notebook; phase headers inside
│
├── data/
│   ├── raw/                    LOCAL ONLY — gitignored (21 GB)
│   ├── processed/
│   └── splits/local_split.json     fixed 97/32 split, seed 42
│
├── logs/experiments/
│   └── experiment_log.csv      every run logged here
│
├── submissions/
│   ├── dist/                   packaged zips ready to upload
│   ├── evidence/               screenshots + submission calendar
│   └── HOW_TO_SUBMIT_BASELINE.md
│
├── docs/
│   ├── competition/            notes, research brief, cheat-sheet
│   └── proposal/
│
├── evaluation/
│   ├── local_harness/
│   └── metrics/
│
├── reports/report.md           fill in Phase 4
├── presentation/               fill in Phase 5
├── GROUP_STATUS.md             master status + checklist
└── PROJECT_PLAN.md             detailed phase-by-phase plan
```

> `data/raw/` is gitignored. Do not commit embeddings, graphs, wheels, or snapshots.

---

## Setup

```bash
git clone https://github.com/RitikaMNeema/data266-gemma4-agent.git
cd data266-gemma4-agent
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

```bash
# Kaggle credentials
python3 -m kaggle auth login

# Accept competition rules (required before first submit)
# https://www.kaggle.com/competitions/gemma-4-developer-agent/rules

# Download competition data
kaggle competitions download -c gemma-4-developer-agent -p data/raw
cd data/raw && unzip -n gemma-4-developer-agent.zip
```

**Notebook:** [`notebooks/group4_gemma4_agent.ipynb`](notebooks/group4_gemma4_agent.ipynb) — one notebook, phase sections inside.

---

## Timeline

| Phase | Window | Deliverable |
|---|---|---|
| 0 — Proposal | Done | Abstract submitted |
| 1 — Setup + baseline | Oct 26 – Nov 1 | Baseline zip + first Kaggle score |
| 2 — Experiments | Nov 2 – Nov 15 | Four tracks; weekly submits |
| 3 — Merge + analysis | Nov 16 – Nov 25 | Best combo; failed approach documented |
| 4 — Final package | Nov 26 – Dec 2 | Final submit; fill `reports/report.md` |
| 5 — Presentation | Early Dec | Slides + peer reviews |

---

## Team — Group 4

| Pod | Members | Responsibility |
|---|---|---|
| **A** | Centhurvelan, Tejas | Environment / harness · baseline agent · coordination |
| **B** | Ameya, Naga | Prompting + reasoning scaffolds · Kaggle submissions + tracking |
| **C** | Rajesh, Ritika | Repository retrieval · tool design · experiment log |
| **D** | Sneha, Prathmesh | LoRA fine-tuning · final report + presentation |

Every member develops 2–3 agent architectures and submits them to the leaderboard independently.  
Contribution table → `reports/report.md`.

---

## Documents

| Document | Path |
|---|---|
| Course brief | [`docs/competition/DATA_266_Group_Project_Fall_2026.pdf`](docs/competition/DATA_266_Group_Project_Fall_2026.pdf) |
| Project proposal | [`docs/proposal/DATA266_Project_Proposal.pdf`](docs/proposal/DATA266_Project_Proposal.pdf) |
| Competition notes | [`docs/competition/competition_notes.md`](docs/competition/competition_notes.md) |
| Phase 2 research brief | [`docs/competition/phase2_research_brief.md`](docs/competition/phase2_research_brief.md) |
| How to submit | [`submissions/HOW_TO_SUBMIT_BASELINE.md`](submissions/HOW_TO_SUBMIT_BASELINE.md) |
| Master status | [`GROUP_STATUS.md`](GROUP_STATUS.md) |
| Final report | [`reports/report.md`](reports/report.md) |

---

*Follow Kaggle competition rules for code sharing. This repository is for Group 4 coursework.*
