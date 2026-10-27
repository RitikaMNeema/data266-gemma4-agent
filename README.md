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
5. Deliver a final report, contribution table, and presentation (G.5).  
6. Maximize improvement over baseline and class standing (G.6).

---

## 3. Method (planned)

| Stage | Description |
|---|---|
| **Baseline** | Minimal Gemma 4 agent: simple system prompt + core tools (`read_file`, `edit_file`, `write_file`, `run_command`, `get_status`, `submit_patch`). No LoRA. |
| **Prompting** | Plan–act–verify / ReAct-style scaffolds | 
| **Retrieval** | Use provided code graphs + 256-d embeddings for localization |
| **Tools / skills** | Stronger edit–test–repair loop |
| **LoRA (optional)** | Adapters trained from successful trajectories |

**Baseline model:** `gemma-4-31b-it-qat-w4a16-ct`  
**Local split:** 97 train / 32 val (seed 42) → `data/splits/local_split.json`

### Agent loop

```mermaid
flowchart LR
  A[Issue + repo] --> B[Gemma 4 ADK agent]
  B --> C[Tools: read / edit / run]
  C --> B
  B --> D[submit_patch]
  D --> E[Harness tests]
  E --> F[PASS / FAIL]
```

A detailed multi-component architecture diagram will be added for the **final report** once prompting, retrieval, tools, and LoRA choices are merged.

---

## 4. Kaggle submission format

Scored artifact is **`submission.zip`** (not a prediction CSV):

```text
submission.zip
├── agent.yaml              # REQUIRED at archive root
├── prompts/
├── configs/
├── eval_config.yaml        # optional per-task budgets
├── skills/                 # optional (each skill needs SKILL.md)
├── sub_agents/             # optional
└── adapters/               # optional LoRA (.safetensors)
```

Source for the Phase 1 baseline: `agent/baseline/`  
Packaged output: `submissions/dist/submission.zip`

---

## 5. Repository structure

```text
data266-gemma4-agent/
├── README.md                 # this file
├── GROUP_STATUS.md           # master done / pending checklist
├── PROJECT_PLAN.md           # short phase summary
├── requirements.txt
├── agent/
│   └── baseline/             # agent.yaml, prompts, configs, eval_config
├── notebooks/
│   ├── 01_competition_setup.ipynb
│   └── 02_baseline_agent.ipynb
├── experiments/
│   ├── prompting/
│   ├── retrieval/
│   ├── tools/
│   └── lora/
├── evaluation/               # local harness / metrics (later)
├── data/
│   ├── raw/                  # Kaggle data — LOCAL ONLY (gitignored)
│   ├── processed/
│   └── splits/               # fixed validation split (committed metadata)
├── logs/experiments/         # experiment log, error analysis
├── submissions/
│   ├── dist/submission.zip
│   └── evidence/             # screenshots, submission calendar
├── docs/
│   ├── competition/          # course brief, notes, cheat-sheet
│   └── proposal/             # submitted proposal PDF
└── reports/final/            # final report (+ slides later if needed)
```

**Convention:** phases are markdown headers inside notebooks (`## Phase 1`, later `## Phase 2`). Do **not** create `phase1/` / `phase2/` folders.

**Local-only data:** `data/raw/` holds competition files (tasks, graphs, embeddings, wheels). Large `snapshots/` (~21 GB) are optional and skipped unless local patch evaluation is needed. Do not commit `data/raw/*`.

---

## 6. How to run (team setup)

```bash
git clone https://github.com/RitikaMNeema/data266-gemma4-agent.git
cd data266-gemma4-agent
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Kaggle auth (once)
python3 -m kaggle auth login
# Accept rules: https://www.kaggle.com/competitions/gemma-4-developer-agent/rules
```

**Notebooks**

1. `notebooks/01_competition_setup.ipynb` — competition notes, explore `tasks.jsonl`, local split  
2. `notebooks/02_baseline_agent.ipynb` — inspect baseline, build `submission.zip`, log score  

**Submit baseline (later):** any teammate → [`submissions/HOW_TO_SUBMIT_BASELINE.md`](submissions/HOW_TO_SUBMIT_BASELINE.md) — upload existing `submissions/dist/submission.zip` (no CSV; data/raw not required).

---

## 7. Timeline

| Phase | Window | Deliverable |
|---|---|---|
| 0 Proposal | Done | One-page abstract submitted |
| 1 Setup + baseline | Oct 26 – Nov 1 | Env, data, baseline zip + **first Kaggle score** |
| 2 Experiments | Nov 2 – Nov 15 | Four tracks; weekly submits |
| 3 Merge + analysis | Nov 16 – Nov 25 | Best combo; failed approach documented |
| 4 Final package | Nov 26 – Dec 2 | Final submit; report + contribution table |
| 5 Presentation | Early Dec | Slides (no fixed folder yet); peer reviews |

Full checkboxes: [`GROUP_STATUS.md`](GROUP_STATUS.md)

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

Roles rotate. Ownership of tracks is recorded in `GROUP_STATUS.md` and the final contribution table.

---

## 9. Documents

| Document | Path |
|---|---|
| Course group-project brief | `docs/competition/DATA_266_Group_Project_Fall_2026.pdf` |
| Submitted proposal | `docs/proposal/DATA266_Project_Proposal.pdf` |
| Competition notes | `docs/competition/competition_notes.md` |
| Technical cheat-sheet | `docs/competition/technical_details.png` |
| Phase 2 research brief | `docs/competition/phase2_research_brief.md` |

---

## 10. License / sharing

Follow Kaggle competition rules for code sharing. Course materials and this repo are for Group 4 coursework unless the instructor or competition requires otherwise.
