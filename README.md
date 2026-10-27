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

---

## 0.0 Architecture

One architecture for the whole project. Phases only implement pieces of it — we do not redesign later.

![Architecture — Analyzer + Coder ADK agent scored by Kaggle harness](reference_docs/architecture.svg)

```mermaid
flowchart TB
    ISSUE["Issue + problem statement"]
    REPO["/workspace — frozen repo"]
    GRAPH["code_graphs/ + embeddings/"]

    subgraph ZIP["submission.zip · Google ADK"]
        direction TB
        ANALYZER["Analyzer — READ-ONLY
        localize · root cause · fix plan"]
        CODER["Coder — Gemma 4 31B QAT
        edit · verify · submit_patch"]
        LORA["adapters/ LoRA — optional"]
        ANALYZER -->|"plan only"| CODER
        LORA -.-> ANALYZER
        LORA -.-> CODER
    end

    subgraph TOOLS["Harness tools"]
        RONLY["read_file · run_command · get_status"]
        WRITE["edit_file · write_file · submit_patch"]
        RET["get_code_neighbors · search_similar_code · get_code_subgraph"]
    end

    subgraph SCORE["Kaggle scoring — two phases"]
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

Competition cheat-sheet: [`reference_docs/technical_details.png`](reference_docs/technical_details.png)

### 0.0.2 Build roadmap

| Phase | Implements |
|---|---|
| **1** | Coder + core tools + simple prompt → `kaggle_submissions/phase1_baseline/` |
| **2.1** | Plan–act–verify prompts → `phase2_prompting_v1/` |
| **2.2** | Budget variants (~5 min band; avoid 8 min) |
| **2.3** | Graph retrieval → `phase2_retrieval_v1/` |
| **2.4** | Analyzer + coder → `phase2_multagent_v1/` |
| **2.5** | LoRA scaffold (train later if needed) |
| **3–5** | Merge best · report · present |

Local split: **97 train / 32 val**, seed 42 → [`data/splits/local_split.json`](data/splits/local_split.json)

---

## 0.1 Read this to avoid confusion

| Topic | Truth |
|---|---|
| What Kaggle scores | A **zip** of agent configs — **not** predictions / CSV |
| What we keep in git | **Folders** under `kaggle_submissions/phase*/` — **do not commit `.zip` files** |
| Phase 1 vs Phase 2 | Folder name starts with `phase1_` or `phase2_` |
| Where to edit agents | **`kaggle_submissions/phase*/`** (source of truth). `experiments/` = budgets + LoRA extras only |
| Do I need `data/raw/` to submit? | **No** — only to explore tasks / build a local harness |
| Snapshots (~21 GB) | **Skip** for Phase 1–2; selective download ~880MB is enough |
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

### 2.3 Open the notebook

```bash
jupyter notebook notebooks/group4_gemma4_agent.ipynb
```

Phases are markdown headers inside **one** notebook (`## Phase 1`, `## Phase 2`, …) — no `phase1/` notebook folders.

### 2.4 Optional — competition data (~880MB)

Prefer notebook cells, or selective download into `data/raw/` (**gitignored**).  
Skip `snapshots/`. Not required for zip/upload.

### 2.5 Daily workflow (local)

| Step | What to do |
|---|---|
| 1 | `git pull` · activate `.venv` |
| 2 | Edit agent under `kaggle_submissions/phase1_baseline/` or `kaggle_submissions/phase2_*/` |
| 3 | Optional: try a budget yaml from `experiments/budgets/` |
| 4 | Log the change in `logs/experiments/experiment_log.csv` |
| 5 | When ready: **zip folder → Kaggle submit** (next section) |

---

## 3.0 Zip and submit to Kaggle

**Anyone on the team can do this.** Full detail: [`kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md`](kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md)

### 3.1 Which folder

| Order | When | Folder | Suggested message |
|---|---|---|---|
| 1 | **By Nov 1** | `kaggle_submissions/phase1_baseline/` | `Group4 Phase1 baseline` |
| 2 | Phase 2 week | `kaggle_submissions/phase2_prompting_v1/` | `Group4 Phase2 prompting_v1` |
| 3 | Phase 2 week | `kaggle_submissions/phase2_retrieval_v1/` | `Group4 Phase2 retrieval_v1` |
| 4 | Phase 2 week | `kaggle_submissions/phase2_multagent_v1/` | `Group4 Phase2 multagent_v1` |

### 3.2 Exact commands (Phase 1 example)

```bash
git pull
cd kaggle_submissions/phase1_baseline
zip -r ../phase1_baseline.zip . -x '*.gitkeep' -x '.DS_Store' -x 'NOTES.md'
cd ../..

python3 -m kaggle competitions submit -c gemma-4-developer-agent \
  -f kaggle_submissions/phase1_baseline.zip \
  -m "Group4 Phase1 baseline"
```

Or upload `phase1_baseline.zip` on the competition **Submit** page.

### 3.3 After Kaggle returns a score

1. Screenshot → `kaggle_submissions/evidence/phase1_baseline.png` (or matching phase2 name)  
2. Fill score in README table below + `logs/experiments/experiment_log.csv`  
3. Tick items in [`GROUP_STATUS.md`](GROUP_STATUS.md)

### 3.4 Score log

| # | Folder | Who | Date | Kaggle score | Evidence | Logged in CSV? |
|---|---|---|---|---|---|---|
| 1 | `phase1_baseline/` | | | | `evidence/phase1_baseline.png` | ☐ |
| 2 | `phase2_prompting_v1/` | | | | `evidence/phase2_prompting_v1.png` | ☐ |
| 3 | `phase2_retrieval_v1/` | | | | `evidence/phase2_retrieval_v1.png` | ☐ |
| 4 | `phase2_multagent_v1/` | | | | `evidence/phase2_multagent_v1.png` | ☐ |

### 3.5 What must be inside the zip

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
| 1 Setup + baseline | Notes, data, split, `phase1_baseline/` | ✅ Local done | **Kaggle baseline by Nov 1** |
| 2 Experiments | Four tracks + failed approach | ✅ Local done | **Weekly Kaggle submits** |
| 3 Merge + analysis | — | 🔜 Nov 16–25 | After scores exist |
| 4–5 Report + present | Outline only | 🔜 Later | Fill `reports/report.md` |

Folder map: [`kaggle_submissions/README.md`](kaggle_submissions/README.md)

---

## 5.0 Repository map

```text
data266-gemma4-agent/
├── README.md
├── GROUP_STATUS.md              ← live checkboxes
├── PROJECT_PLAN.md
├── requirements.txt
├── agent/baseline/              ← Phase 1 source
├── experiments/                 ← budgets/ + lora/ only (no duplicate agents)
├── notebooks/group4_gemma4_agent.ipynb
├── kaggle_submissions/
│   ├── phase1_baseline/         ← Phase 1 — zip & upload
│   ├── phase2_prompting_v1/
│   ├── phase2_retrieval_v1/
│   ├── phase2_multagent_v1/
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

---

## 6.0 Timeline

| Phase | Window | Deliverable |
|---|---|---|
| 0 — Proposal | Done | Abstract submitted |
| 1 — Setup + baseline | Oct 26 – Nov 1 | `phase1_baseline/` + first Kaggle score |
| 2 — Experiments | Nov 2 – Nov 15 | Four tracks; weekly submits |
| 3 — Merge + analysis | Nov 16 – Nov 25 | Best combo; failed approach |
| 4 — Final package | Nov 26 – Dec 2 | Final submit; fill report |
| 5 — Presentation | Early Dec | Slides + peer reviews |

---

## 7.0 Troubleshooting

| Problem | Fix |
|---|---|
| Submit returns **403** / Forbidden | Accept competition **Rules** in browser; re-login `kaggle auth login` |
| “Where is the zip?” | There is none in git — zip a `kaggle_submissions/phase*/` folder locally (§3.2) |
| Huge download | Skip `snapshots/`; use selective / notebook download (~880MB) |
| Unsure what to edit | Phase folders under `kaggle_submissions/`; extras only in `experiments/budgets` + `experiments/lora` |
| Score not recorded for course | Screenshot + CSV + `GROUP_STATUS.md` the same day |

---

## 8.0 Reference docs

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
