# data266-gemma4-agent

**DATA 266 · Fall 2026 · Group 4**  
Kaggle: [Google — The Gemma 4 Developer Agent Competition](https://www.kaggle.com/competitions/gemma-4-developer-agent)

Build an autonomous software-engineering agent on **Gemma 4** (Google ADK). Given a GitHub-style issue and a frozen Python repo, the agent must produce a patch that passes validation tests (SWE-bench style). Score = **% of issues resolved**.

| | |
|---|---|
| Course weight | 35 marks (G.1–G.6) |
| Baseline on Kaggle | by **Nov 1, 2026** |
| Final Kaggle deadline | **Dec 2, 2026** |
| Live checklist | **[`GROUP_STATUS.md`](GROUP_STATUS.md)** ← update this as work finishes |

---

## Problem in one paragraph

The harness places the agent in `/workspace` with an issue description (and optional graphs/embeddings). The agent uses tools (`read_file`, `edit_file`, `run_command`, …) to localize and fix the bug, then calls `submit_patch`. Hidden tests grade the patch PASS/FAIL. Public set: **129** tasks (FastAPI, Requests, Rich, HTTPX); leaderboard uses private repos.

---

## Approach

**Phase 1 baseline (now):** minimal ADK agent — simple prompt + core tools, no LoRA, packaged as `submission.zip`.

**Later improvements (same local val split):**

| Track | Idea | Folder |
|---|---|---|
| Prompting | Plan–act–verify (ReAct-style) scaffolds | `experiments/prompting/` |
| Retrieval | Code graphs + 256-d embeddings for file/symbol ranking | `experiments/retrieval/` |
| Tools | Stronger edit/test loop, skills | `experiments/tools/` |
| LoRA | Optional adapters from good trajectories | `experiments/lora/` |

Every member still builds **2–3** agent variants over the semester (course rule). Roles can rotate; the checklist in `GROUP_STATUS.md` stays the source of truth.

### Agent loop (high level)

```mermaid
flowchart LR
  A[Issue + repo in /workspace] --> B[Gemma 4 ADK agent]
  B --> C{Tools}
  C --> D[read / search / edit / run_command]
  D --> B
  B --> E[submit_patch]
  E --> F[Harness runs tests]
  F --> G[PASS or FAIL]
```

A full architecture diagram (sub-agents, LoRA, retrieval) is **not required for Phase 1**. Add one in the final report / slides when the merged design is stable. This small loop is enough for the README.

---

## What we submit to Kaggle

Not a CSV notebook — a zip the harness compiles into an ADK agent:

```text
submission.zip
├── agent.yaml          # required at zip root
├── prompts/
├── configs/
├── eval_config.yaml    # optional budgets
├── skills/             # optional
├── sub_agents/         # optional
└── adapters/           # optional LoRA
```

Baseline files live in `agent/baseline/`. Package with `notebooks/02_baseline_agent.ipynb` → `submissions/dist/submission.zip`.

**Model (baseline):** `gemma-4-31b-it-qat-w4a16-ct`  
**Limits:** ~12h total scoring budget · 1 submission / day · offline sandbox

---

## Repo layout

```text
agent/baseline/     # what goes into submission.zip
experiments/        # prompting | retrieval | tools | lora
notebooks/          # shared work (Phase headers inside notebooks, not folders)
data/raw/           # Kaggle data — LOCAL ONLY (gitignored)
data/splits/        # fixed local validation split
evaluation/         # local harness / metrics later
logs/experiments/   # experiment log + failed approaches
submissions/dist/   # packaged zip
submissions/evidence/
docs/competition/   # assignment brief, notes, cheat-sheet
docs/proposal/      # submitted proposal
reports/final/      # final report
presentation/
GROUP_STATUS.md     # master done/pending checklist
```

**Local vs GitHub:** large competition files under `data/raw/` (embeddings, graphs, later snapshots) stay on each machine. Docs PDFs in `docs/` are shared in the repo for the team.

---

## Getting started (team)

1. Clone the repo; create a venv; `pip install -r requirements.txt`
2. Kaggle auth once: `python3 -m kaggle auth login` (and accept competition rules)
3. Download **Phase 1–2 essentials** (skip `snapshots/` ~21 GB unless you need local patch runs):
   - Need at least: `tasks.jsonl`, `sample_submission/`, preferably `graphs/` + `embeddings/`
4. Run notebooks in order:
   - [`notebooks/01_competition_setup.ipynb`](notebooks/01_competition_setup.ipynb) — notes, explore, local split  
   - [`notebooks/02_baseline_agent.ipynb`](notebooks/02_baseline_agent.ipynb) — inspect agent, build zip, log score  
5. **End of Phase 1:** upload `submissions/dist/submission.zip`, save evidence, log baseline score in `logs/experiments/experiment_log.csv`

Notebook convention: use markdown headers like `## Phase 1 — …` now; add `## Phase 2 — …` in the same notebook when that work starts (no `phase1/` folders).

---

## Timeline (summary)

| Phase | Window | Goal |
|---|---|---|
| 0 Proposal | done | Abstract submitted |
| 1 Setup + baseline | Oct 26 – Nov 1 | Data + zip + **first Kaggle score** |
| 2 Experiments | Nov 2 – Nov 15 | Four tracks + weekly submits |
| 3 Merge + errors | Nov 16 – Nov 25 | Best combo + failed approach written |
| 4 Final | Nov 26 – Dec 2 | Best submit + report + contribution table |
| 5 Present | Early Dec | Slides + peer reviews |

Details and checkboxes: [`GROUP_STATUS.md`](GROUP_STATUS.md) · short plan: [`PROJECT_PLAN.md`](PROJECT_PLAN.md)

---

## Team — Group 4

Ameya Satish Khond · Centhurvelan Ramalingam Sakthivel · Naga Sai Haritha Gottumukkala · Prathmesh Mankar · Rajesh Paruchuri · Ritika Mukesh Neema · Sneha Singh · Tejas Nandkishor Sawant

---

## References (competition + proposal)

- Competition overview / data / rules on Kaggle  
- Proposal PDF: `docs/proposal/DATA266_Project_Proposal.pdf`  
- Course brief: `docs/competition/DATA_266_Group_Project_Fall_2026.pdf`  
- Team cheat-sheet: `docs/competition/technical_details.png`
