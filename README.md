# DATA 266 Group Project — Gemma 4 Developer Agent

**Course:** DATA 266 · Generative AI · Fall 2026 · San José State University  
**Team:** Group 4  
**Competition:** [Google — The Gemma 4 Developer Agent](https://www.kaggle.com/competitions/gemma-4-developer-agent)  
**Repo:** https://github.com/RitikaMNeema/data266-gemma4-agent

| Item | Detail |
|---|---|
| Course weight | 35 marks (G.1–G.6) |
| Metric | % of software issues resolved (PASS/FAIL after tests) |
| Baseline deadline (course) | November 1, 2026 |
| Final Kaggle deadline | December 2, 2026 |
| Status tracker | [`GROUP_STATUS.md`](GROUP_STATUS.md) |
| Final report | [`reports/report.md`](reports/report.md) |

---

## Current status (short)

| Item | Status |
|---|---|
| Proposal | Done |
| Phase 1 local (notes, data, split, baseline zip) | Done |
| Kaggle baseline submit | Deferred — zip ready; upload by Nov 1 |
| Phase 2 experiments | **Local complete** — 4 zips ready; Kaggle deferred |
| Final report body | Outline only in `reports/report.md` |

**Anyone submitting the baseline:** [`submissions/HOW_TO_SUBMIT_BASELINE.md`](submissions/HOW_TO_SUBMIT_BASELINE.md)  
Upload `submissions/dist/submission.zip` (agent zip, **not** a prediction CSV). `data/raw/` is **not** required just to submit.

---

## 1. Project overview

This project enters an active Kaggle competition where teams build an **autonomous software-engineering agent** on **Gemma 4** using the **Google Agent Development Kit (ADK)**.

**Task (SWE-bench style):** given a GitHub-style issue and a frozen Python repository, the agent must navigate the codebase, edit files with harness tools, and produce a patch that passes validation tests.

**Public data:** 129 tasks from FastAPI, Requests, Rich, and HTTPX.  
**Leaderboard:** ~120 private-repo tasks. Scoring window ≈ **12 hours** total; **1 submission per day**.

We establish an early **baseline**, then improve through controlled experiments on prompting, retrieval, tools, and optional LoRA — logging every change against a fixed local validation split.

---

## 2. Objectives

1. Understand the competition task, data, rules, and submission format (G.1).  
2. Build a reproducible ADK agent pipeline and submit a valid baseline (G.1–G.2).  
3. Compare at least two meaningful improvement strategies; document one failed approach (G.3).  
4. Submit regularly and track Kaggle performance over time (G.4).  
5. Deliver a final report (`reports/report.md`), contribution table, and presentation (G.5).  
6. Maximize improvement over baseline and class standing (G.6).

---

## 3. Full project architecture (we follow this end-to-end)

**One architecture for the whole project.** Phases only *implement* pieces of it — we do not redesign later.

```mermaid
flowchart TB
  subgraph IN["INPUT"]
    ISSUE[GitHub-style issue]
    REPO["/workspace repo snapshot"]
    GRAPH["graphs/ + embeddings/"]
  end

  subgraph ZIP["SUBMISSION.ZIP — Google ADK"]
    PROMPT["prompts: system.md + analyzer.md"]
    CFG["configs/sampling.yaml"]
    EVAL["eval_config ≈ 5 min/task · 24–28 tool calls"]
    ANALYZER["Analyzer sub-agent — READ-ONLY\nlocalize · root cause · fix plan\nONLY: read / run_command / graph tools\nNO edit · write · submit_patch"]
    CODER["Coder agent — Gemma 4 31B\nedit · verify · submit_patch\ncore + graph tools"]
    LORA["adapters/ LoRA — optional, last"]
    SKILL["skills/ — optional repeatable workflows"]
    PROMPT --> ANALYZER
    PROMPT --> CODER
    CFG --> ANALYZER
    CFG --> CODER
    EVAL -.-> CODER
    LORA -.-> ANALYZER
    LORA -.-> CODER
    SKILL -.-> CODER
    ANALYZER -->|"agent_tool: plan only"| CODER
  end

  subgraph TOOLS["HARNESS TOOLS"]
    CORE_RO["Read path: read_file · run_command · get_status"]
    CORE_W["Write path: edit_file · write_file · submit_patch"]
    RET["Retrieval: get_code_neighbors\nsearch_similar_code · get_code_subgraph"]
  end

  subgraph HARNESS["KAGGLE HARNESS — two phases"]
    AGENT_PHASE["Phase A — Agent run\nproduce git patch under budget"]
    VERIFY["Phase B — Verification\nfresh checkout · apply patch · pytest"]
    SCORE["Leaderboard = % issues PASS"]
  end

  ISSUE --> ANALYZER
  REPO --> CODER
  GRAPH --> RET
  ANALYZER --> CORE_RO
  ANALYZER --> RET
  CODER --> CORE_RO
  CODER --> CORE_W
  CODER --> RET
  CODER --> AGENT_PHASE
  AGENT_PHASE --> VERIFY --> SCORE
```

### Design rules (fixed for the project)

| Rule | Detail |
|---|---|
| Model | `gemma-4-31b-it-qat-w4a16-ct` for every agent / sub-agent |
| Analyzer | **Read-only** — no `edit_file` / `write_file` / `submit_patch` |
| Coder | Owns edits + `submit_patch` |
| Workflow | localize → reproduce → minimal patch → short verify → submit |
| Retrieval | Graph tools + embeddings (not Wikipedia RAG) |
| Budget | ~5 min/task to protect the 12h total; one knob per experiment |
| Scoring | Two-phase harness: agent patch, then **fresh** pytest (never edit tests) |
| LoRA / skills | Optional; LoRA only after prompting + tools plateau |
| Logging | Every run → `logs/experiments/experiment_log.csv` |

### Build roadmap (same architecture, filled over time)

| Phase | Implements |
|---|---|
| **1** | Coder + core tools + simple prompt + zip *(local done; Kaggle submit by Nov 1)* |
| **2.1** | Full plan–act–verify prompts |
| **2.2** | Production `eval_config` / sampling |
| **2.3** | Graph retrieval tools |
| **2.4** | Analyzer + coder (read-only vs write split) |
| **2.5** | Optional LoRA / skills |
| **3** | Merge best config; failed-approach write-up |
| **4** | Final zip; fill `reports/report.md` |
| **5** | Present this architecture + results |

**Local split:** 97 train / 32 val · seed 42 · `data/splits/local_split.json`  
**Plan:** [`PROJECT_PLAN.md`](PROJECT_PLAN.md) · **Research:** [`docs/competition/phase2_research_brief.md`](docs/competition/phase2_research_brief.md)

## 4. Kaggle submission format

Scored artifact is **`submission.zip`** (not a prediction CSV):

```text
submission.zip
├── agent.yaml              # REQUIRED at archive root
├── prompts/
├── configs/
├── eval_config.yaml        # optional per-task budgets
├── skills/                 # optional
├── sub_agents/             # optional
└── adapters/               # optional LoRA
```

Baseline source: `agent/baseline/`  
Packaged zip: `submissions/dist/submission.zip`

---

## 5. Repository structure

```text
data266-gemma4-agent/
├── README.md
├── GROUP_STATUS.md
├── PROJECT_PLAN.md
├── requirements.txt
├── agent/baseline/           # Phase 1 agent config
├── notebooks/
│   ├── 01_competition_setup.ipynb
│   ├── 02_baseline_agent.ipynb
│   └── 03_experiments.ipynb
├── experiments/              # prompting | retrieval | tools | lora
├── evaluation/
├── data/
│   ├── raw/                  # LOCAL ONLY (gitignored)
│   ├── processed/
│   └── splits/
├── logs/experiments/
├── submissions/
│   ├── dist/submission.zip
│   ├── evidence/
│   └── HOW_TO_SUBMIT_BASELINE.md
├── docs/
│   ├── competition/
│   └── proposal/
└── reports/
    └── report.md             # final report outline → fill in Phase 4
```

**Convention:** use `## Phase 1` / `## Phase 2` markdown headers inside notebooks — no `phase1/` folders.  
**Local-only:** do not commit `data/raw/*` (embeddings/graphs/wheels; snapshots optional ~21 GB).

---

## 6. How to run (team setup)

```bash
git clone https://github.com/RitikaMNeema/data266-gemma4-agent.git
cd data266-gemma4-agent
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python3 -m kaggle auth login
# Accept rules: https://www.kaggle.com/competitions/gemma-4-developer-agent/rules
```

**Notebooks**

1. [`notebooks/01_competition_setup.ipynb`](notebooks/01_competition_setup.ipynb) — notes, explore tasks, local split  
2. [`notebooks/02_baseline_agent.ipynb`](notebooks/02_baseline_agent.ipynb) — package / inspect baseline zip  

**Submit baseline:** [`submissions/HOW_TO_SUBMIT_BASELINE.md`](submissions/HOW_TO_SUBMIT_BASELINE.md)

---

## 7. Timeline

| Phase | Window | Deliverable |
|---|---|---|
| 0 Proposal | Done | Abstract submitted |
| 1 Setup + baseline | Oct 26 – Nov 1 | Baseline zip + first Kaggle score |
| 2 Experiments | Nov 2 – Nov 15 | Four tracks; weekly submits |
| 3 Merge + analysis | Nov 16 – Nov 25 | Best combo; failed approach |
| 4 Final package | Nov 26 – Dec 2 | Final submit; fill `reports/report.md` |
| 5 Presentation | Early Dec | Slides + peer reviews |

Full checkboxes: [`GROUP_STATUS.md`](GROUP_STATUS.md) · Phase-by-phase work: [`PROJECT_PLAN.md`](PROJECT_PLAN.md)

---

## 8. Team — Group 4

| Member |
|---|
| Ameya Satish Khond |
| Centhurvelan Ramalingam Sakthivel |
| Naga Sai Haritha Gottumukkala |
| Prathmesh Mankar |
| Rajesh Paruchuri |
| Ritika Mukesh Neema |
| Sneha Singh |
| Tejas Nandkishor Sawant |

Roles rotate. Record real ownership in `GROUP_STATUS.md` and the contribution table in `reports/report.md`.

---

## 9. Documents

| Document | Path |
|---|---|
| Course brief | `docs/competition/DATA_266_Group_Project_Fall_2026.pdf` |
| Proposal | `docs/proposal/DATA266_Project_Proposal.pdf` |
| Competition notes | `docs/competition/competition_notes.md` |
| Technical cheat-sheet | `docs/competition/technical_details.png` |
| Phase 2 research brief | `docs/competition/phase2_research_brief.md` |
| How to submit baseline | `submissions/HOW_TO_SUBMIT_BASELINE.md` |
| Phase 2 local packages | `submissions/PHASE2_LOCAL_PACKAGES.md` |
| **Final report** | [`reports/report.md`](reports/report.md) |

---

## 10. License / sharing

Follow Kaggle competition rules for code sharing. This repo is for Group 4 coursework unless the instructor or competition requires otherwise.
