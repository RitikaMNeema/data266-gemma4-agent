# Gemma 4 Developer Agent

> **DATA 266 · Generative AI · Fall 2026 · San José State University**  
> Kaggle: [Google — The Gemma 4 Developer Agent](https://www.kaggle.com/competitions/gemma-4-developer-agent)

Autonomous software-engineering agent on **Gemma 4** (Google ADK): given a GitHub-style issue and a frozen Python repo, localize the bug, edit with harness tools, and submit a patch that passes tests.

| Metric | Model | Budget | Course |
|---|---|---|---|
| % issues resolved (PASS/FAIL) | `gemma-4-31b-it-qat-w4a16-ct` | ~12 h · 1 submit/day | 35 marks (G.1–G.6) |

---

## Architecture

One architecture for the whole project. Phases only fill pieces in — no redesign later.

![Architecture — Analyzer + Coder ADK agent scored by Kaggle harness](docs/architecture.svg)

```mermaid
flowchart TB
    ISSUE["Issue + problem statement"]
    REPO["/workspace — frozen repo"]
    GRAPH["code_graphs/ + embeddings/"]

    subgraph ZIP["submission.zip · Google ADK"]
        direction TB
        ANALYZER["Analyzer — READ-ONLY
        localize · root cause · fix plan
        read / run / graph tools only"]
        CODER["Coder — Gemma 4 31B QAT
        edit · verify · submit_patch"]
        LORA["adapters/ LoRA — optional"]
        ANALYZER -->|"plan only"| CODER
        LORA -.-> ANALYZER
        LORA -.-> CODER
    end

    subgraph HARNESS["Harness tools"]
        RONLY["read_file · run_command · get_status"]
        WRITE["edit_file · write_file · submit_patch"]
        RET["get_code_neighbors · search_similar_code · get_code_subgraph"]
    end

    subgraph LIFECYCLE["Scoring — two phases"]
        S1["Agent run → git patch"] --> S2["Fresh checkout · apply · pytest"] --> S3["% issues PASS"]
    end

    ISSUE --> ANALYZER
    ISSUE --> CODER
    REPO --> CODER
    GRAPH --> RET
    ANALYZER --> RONLY
    ANALYZER --> RET
    CODER --> WRITE
    CODER --> RONLY
    CODER --> RET
    WRITE --> S1
```

### Design rules

| Rule | Detail |
|---|---|
| Model | `gemma-4-31b-it-qat-w4a16-ct` on every agent / sub-agent |
| Analyzer | Read-only — no `edit_file` / `write_file` / `submit_patch` |
| Coder | Owns edits + `submit_patch` |
| Workflow | localize → reproduce → minimal patch → short verify → submit |
| Retrieval | Graph tools + embeddings (not Wikipedia RAG) |
| Budget | ~5 min/task · ~24–28 tool calls |
| LoRA | Only after prompting + retrieval plateau |
| Logging | Every run → `logs/experiments/experiment_log.csv` |

Cheat-sheet image: [`docs/technical_details.png`](docs/technical_details.png)

---

## Setup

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

**Optional data (~880MB):** download into `data/raw/` (gitignored). Skip `snapshots/` (~21GB). Not required just to zip/upload.

**Submit (zip a phase folder locally — do not commit zips):**

```bash
cd submissions/phase1_baseline
zip -r ../phase1_baseline.zip . -x '*.gitkeep' -x '.DS_Store'
python3 -m kaggle competitions submit -c gemma-4-developer-agent \
  -f ../phase1_baseline.zip -m "Group4 Phase1 baseline"
```

Full steps: [`submissions/HOW_TO_SUBMIT_BASELINE.md`](submissions/HOW_TO_SUBMIT_BASELINE.md) · folder map: [`submissions/README.md`](submissions/README.md)

---

## Current status

| Phase | Status | What's pending |
|---|---|---|
| Proposal | ✅ Done | — |
| Phase 1 — setup, data, split, baseline folder | ✅ Local done | **Kaggle baseline by Nov 1** |
| Phase 2 — experiments (4 tracks) | ✅ Local done | **Weekly Kaggle submits** |
| Phase 3 — merge + analysis | 🔜 Nov 16–25 | After scores |
| Final report + presentation | 🔜 Nov 26–Early Dec | — |

Live checkboxes: [`GROUP_STATUS.md`](GROUP_STATUS.md) · Report: [`reports/report.md`](reports/report.md)

### Which folder to zip

| Order | Phase | Folder |
|---|---|---|
| 1 | Phase 1 (by Nov 1) | `submissions/phase1_baseline/` |
| 2 | Phase 2 | `submissions/phase2_prompting_v1/` |
| 3 | Phase 2 | `submissions/phase2_retrieval_v1/` |
| 4 | Phase 2 | `submissions/phase2_multagent_v1/` |

---

## Submission format

Kaggle scores a **zip** (not a CSV). We keep **folders** in git; zip locally before upload.

```text
agent.yaml              # REQUIRED at archive root
prompts/
configs/
eval_config.yaml
sub_agents/             # optional
adapters/               # optional LoRA
```

---

## Repository structure

```text
data266-gemma4-agent/
├── agent/baseline/              # Phase 1 source
├── experiments/                 # prompting | retrieval | tools | lora
├── notebooks/group4_gemma4_agent.ipynb
├── submissions/
│   ├── phase1_baseline/         # Phase 1 — zip & upload
│   ├── phase2_prompting_v1/
│   ├── phase2_retrieval_v1/
│   ├── phase2_multagent_v1/
│   ├── evidence/                # score screenshots (later)
│   └── HOW_TO_SUBMIT_BASELINE.md
├── data/splits/local_split.json # 97/32 · seed 42
├── data/raw/                    # LOCAL ONLY (gitignored)
├── logs/experiments/
├── docs/                        # architecture.svg, notes, PDFs
├── reports/report.md
├── GROUP_STATUS.md
└── PROJECT_PLAN.md
```

---

## Timeline

| Phase | Window | Deliverable |
|---|---|---|
| 0 — Proposal | Done | Abstract submitted |
| 1 — Setup + baseline | Oct 26 – Nov 1 | Baseline folder + first Kaggle score |
| 2 — Experiments | Nov 2 – Nov 15 | Four tracks; weekly submits |
| 3 — Merge + analysis | Nov 16 – Nov 25 | Best combo; failed approach |
| 4 — Final package | Nov 26 – Dec 2 | Final submit; fill `reports/report.md` |
| 5 — Presentation | Early Dec | Slides + peer reviews |

---

## Documents

| Document | Path |
|---|---|
| Course brief | [`docs/DATA_266_Group_Project_Fall_2026.pdf`](docs/DATA_266_Group_Project_Fall_2026.pdf) |
| Proposal | [`docs/proposal/DATA266_Project_Proposal.pdf`](docs/proposal/DATA266_Project_Proposal.pdf) |
| Competition notes | [`docs/competition_notes.md`](docs/competition_notes.md) |
| Architecture diagram | [`docs/architecture.svg`](docs/architecture.svg) |
| Phase 2 research | [`docs/phase2_research_brief.md`](docs/phase2_research_brief.md) |
| Submit folders | [`submissions/README.md`](submissions/README.md) |
| How to zip + upload | [`submissions/HOW_TO_SUBMIT_BASELINE.md`](submissions/HOW_TO_SUBMIT_BASELINE.md) |
| Master status | [`GROUP_STATUS.md`](GROUP_STATUS.md) |
| Final report | [`reports/report.md`](reports/report.md) |

---

Follow Kaggle competition rules for code sharing.
