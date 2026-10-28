# Retrieval-Guided, Tool-Using Software Agents on Gemma 4:  
A Controlled Study of Prompting, Navigation, and Multi-Agent Strategies

**DATA 266 — Generative AI · Fall 2026 · San José State University**  
**Group 4:** Ameya Satish Khond, Centhurvelan Ramalingam Sakthivel, Naga Sai Haritha Gottumukkala, Prathmesh Mankar, Rajesh Paruchuri, Ritika Mukesh Neema, Sneha Singh, Tejas Nandkishor Sawant  

**Competition:** [Google — The Gemma 4 Developer Agent](https://www.kaggle.com/competitions/gemma-4-developer-agent)  
**Repo:** [data266-gemma4-agent](https://github.com/RitikaMNeema/data266-gemma4-agent)  
**Live status:** [`GROUP_STATUS.md`](../GROUP_STATUS.md) · **Plan:** [`PROJECT_PLAN.md`](../PROJECT_PLAN.md)

---

## Abstract

We enter the Gemma 4 Developer Agent competition on Kaggle, where an autonomous agent must navigate a frozen Python repository, reason about a GitHub-style issue, and produce a patch that passes hidden validation tests. Using the required Gemma 4 quantized instruction model and Google’s Agent Development Kit (ADK), we build a reproducible agent pipeline and improve it through controlled experiments. Phase 1 establishes a minimal single-agent baseline (simple prompt + core harness tools) and a fixed local validation split (97 train / 32 val). Phase 2 compares three strategies—plan–act–verify prompting, graph-based code retrieval, and a read-only analyzer plus coder multi-agent design—while documenting budget tuning and one failed approach (an 8-minute-per-task eval budget). LoRA adapters are scaffolded but deferred until the agent loop and Kaggle scores stabilize. Official leaderboard scores are pending team Kaggle uploads (baseline by Nov 1; Phase 2 submits on a weekly team schedule). This report covers work through Phase 2; Phase 3–5 will merge the best components, complete error analysis, and fill final results.

**Index terms:** software engineering agents, large language models, code retrieval, multi-agent systems, Kaggle, Gemma 4

---

## 1. Goals and objectives

| Goal | How we address it |
|---|---|
| Understand the competition | Task, metric, zip submission format, model/tool constraints (G.1) |
| Establish a valid baseline | Minimal ADK agent → `kaggle_submissions/phase1_baseline/` (G.2) |
| Improve beyond baseline | ≥2 controlled strategies with logged changes (G.3) |
| Track Kaggle performance | Regular submits, score log, screenshots (G.4) |
| Document failure | Ineffective 8-minute budget written up (G.3) |
| Deliver report + presentation | This document (Phases 1–2 filled; results after scores) |

**Team milestones (from proposal):** baseline submitted by Nov 1, 2026; Phase 2 experiments Nov 2–15; merge Nov 16–25; final package by Dec 2, 2026.

---

## 2. Introduction

Software-engineering benchmarks such as SWE-bench ask models to localize bugs and edit real repositories under test constraints. The Gemma 4 Developer Agent competition packages this setting on Kaggle: given an issue and a frozen repo, a Gemma 4 agent must use harness tools, edit code, and submit a patch that is graded PASS/FAIL after hidden tests. The official metric is the **percentage of issues resolved**.

Our objective is to (1) ship a valid baseline early, (2) improve resolve rate with controlled changes to prompts, retrieval, and agent structure, and (3) document what helps versus what does not. We use one fixed architecture for the project—an optional read-only **analyzer** and a **coder** that owns edits—and implement pieces of it across phases rather than redesigning later.

---

## 3. Competition understanding (G.1)

| Item | Detail |
|---|---|
| **Task** | Navigate repo → reason about issue → patch → pass validation |
| **Inputs** | Issue text; frozen repo at `/workspace`; optional code graphs + 256-d embeddings; offline wheels |
| **Actions** | Harness tools (`read_file`, `edit_file`, `write_file`, `run_command`, …) and `submit_patch` |
| **Metric** | % issues resolved (PASS/FAIL after apply + hidden pytest) |
| **Submit artifact** | Zip with `agent.yaml` at archive root (not a CSV) |
| **Model** | Required Gemma 4 QAT: `gemma-4-31b-it-qat-w4a16-ct` |
| **Budget** | ~12 hours total compute across tasks; **1 Kaggle submit / day** |
| **Public data** | 129 tasks (FastAPI, Requests, Rich, HTTPX); ~120 hidden for LB |

Notes: [`reference_docs/competition_notes.md`](../reference_docs/competition_notes.md) · cheat-sheet: [`reference_docs/technical_details.png`](../reference_docs/technical_details.png)

---

## 4. Data and environment (G.2)

### 4.1 Dataset

The public development set provides `tasks.jsonl`, code graphs, embeddings, wheels, and a sample agent. Full competition assets are about **~20–21 GB** (including `snapshots/`). **Team standard:** selective download into `data/raw/` (~**880 MB**), skipping `snapshots/`. Data are gitignored; see README §2.4.

### 4.2 Local validation split

| Split | Count | Seed |
|---|---|---|
| Train | 97 | 42 |
| Val | 32 | 42 |

Path: [`data/splits/local_split.json`](../data/splits/local_split.json)

### 4.3 Stack

- **Model:** Gemma 4 31B IT QAT (competition-required)  
- **Framework:** Google ADK / YAML agent configs  
- **Repo layout:** submit folders under `kaggle_submissions/`; extras under `experiments/`  
- **Logging:** `logs/experiments/experiment_log.csv`

---

## 5. Architecture (design rules)

One architecture for the whole project (diagram: [`reference_docs/architecture.svg`](../reference_docs/architecture.svg)):

| Rule | Detail |
|---|---|
| Same model | Gemma 4 QAT on every agent / sub-agent |
| Analyzer | Read-only — no `edit_file` / `write_file` / `submit_patch` |
| Coder | Owns edits + `submit_patch` |
| Workflow | localize → reproduce → minimal patch → short verify → submit |
| Retrieval | Competition graph tools + embeddings (not Wikipedia RAG) |
| Budget | ~5 min/task · ~24–28 tool calls (protect the 12 h window) |
| LoRA | Optional / last — only after prompt + tools plateau **and** Kaggle scores exist |

---

## 6. Phase 1 — Baseline agent (G.2)

### 6.1 Design

Minimal single-agent baseline: simple system prompt, core file/search/edit tools, no graph retrieval, no LoRA. Compared against the official sample in [`reference_docs/baseline_vs_sample.md`](../reference_docs/baseline_vs_sample.md).

| Artifact | Path |
|---|---|
| Dev source | `agent/baseline/` |
| Submit folder | `kaggle_submissions/phase1_baseline/` |

### 6.2 Baseline result

| Run | Date | Kaggle score | Notes |
|---|---|---|---|
| `baseline_v1` | *pending* | *pending* | Folder ready; team submit by **Nov 1** |

---

## 7. Phase 2 — Methods and experiments (G.3)

Research before coding: [`reference_docs/phase2_research_brief.md`](../reference_docs/phase2_research_brief.md).  
Local packages are complete; **Kaggle scores fill in after uploads**.

### 7.1 Strategy overview

| Strategy | Submit folder | What changed vs baseline | Expected benefit |
|---|---|---|---|
| Prompting v1 | `kaggle_submissions/phase2_prompting_v1/` | Plan–act–verify prompt; ~5 min / ~28 calls | Better localization; fewer endless loops |
| Retrieval v1 | `kaggle_submissions/phase2_retrieval_v1/` | + graph tools + retrieval instructions | Better file/symbol finding |
| Multi-agent v1 | `kaggle_submissions/phase2_multagent_v1/` | Read-only analyzer + coder | Separate diagnose vs edit context |
| Budget variants | `experiments/budgets/` | 4m/5m/8m configs | Protect wall-clock; tune one knob |
| LoRA (deferred) | `experiments/lora/` | Scaffold only | Train later if loop plateaus |

Team submit targets (1/day): prompting **Nov 2**, retrieval **Nov 9**, multi-agent **Nov 15**.

### 7.2 Prompting

System prompt encodes a short loop: localize the bug, reproduce with a focused command, apply a minimal patch, run a short verify, then `submit_patch`. Eval budget kept near ~5 minutes and ~24–28 tool calls.

### 7.3 Retrieval

Adds competition graph tools (`get_code_neighbors`, `search_similar_code`, `get_code_subgraph`, …) and prompt text that prefers graph/embedding search before blind file walks. This is **code-graph retrieval**, not classic document RAG.

### 7.4 Multi-agent (analyzer + coder)

Two-agent ADK layout: analyzer proposes localization and a fix plan without write tools; coder performs edits and submits. Intended to reduce context pollution versus a single flat agent.

### 7.5 LoRA (optional — deferred)

Scaffold only (`experiments/lora/`). We defer training until (1) prompting/tools/retrieval have Kaggle numbers and (2) the agent loop is stable. Rationale also in notebook Phase 2.5.

### 7.6 Failed / ineffective approach (required)

| Item | Detail |
|---|---|
| Approach | Generous per-task budget (`max_time_minutes: 8`, high tool limits) |
| Config | `experiments/budgets/eval_8m_32.yaml` |
| Why ineffective | ~12 h / ~120 tasks ≈ 5–6 min/task; 8-minute configs often exhaust wall-clock and yield no usable score |
| Lesson | Budget is part of the architecture; prefer ~5 min / ~24–28 calls; change one knob per submit |

Full write-up: [`logs/experiments/failed_approach.md`](../logs/experiments/failed_approach.md)

---

## 8. Results (G.4) — through Phase 2

Scores are **pending** until the team uploads zips and logs evidence.

| Date (target) | Folder submitted | Kaggle score | Public LB | Evidence |
|---|---|---|---|---|
| Nov 1 | `phase1_baseline/` | | | `evidence/phase1_baseline.png` |
| Nov 2 | `phase2_prompting_v1/` | | | `evidence/phase2_prompting_v1.png` |
| Nov 9 | `phase2_retrieval_v1/` | | | `evidence/phase2_retrieval_v1.png` |
| Nov 15 | `phase2_multagent_v1/` | | | `evidence/phase2_multagent_v1.png` |

| Strategy | vs baseline (when scored) |
|---|---|
| Prompting v1 | *TBD* |
| Retrieval v1 | *TBD* |
| Multi-agent v1 | *TBD* |

Tracking: [`logs/experiments/experiment_log.csv`](../logs/experiments/experiment_log.csv) · [`logs/experiments/performance_over_time.md`](../logs/experiments/performance_over_time.md) · comparison table: [`logs/experiments/strategy_comparison.md`](../logs/experiments/strategy_comparison.md)

---

## 9. Challenges and resources (so far)

| Challenge | Mitigation (Phase 1–2) |
|---|---|
| ~12 h wall-clock across many tasks | Cap ~5 min/task; avoid 8-minute eval |
| Truncated tool stdout | Prefer short pytest / `tail`; small `read_file` windows |
| Localization under limited context | Graph tools + plan–act–verify; analyzer/coder split |
| Large data footprint (~20–21 GB full) | Selective ~880 MB download; skip `snapshots/` |
| 1 submit / day | Team schedule for baseline + three Phase 2 folders |
| LoRA compute vs course timeline | Scaffold only; train only if needed after scores |

Phase 3 will deepen failure analysis once Kaggle numbers exist.

---

## 10. Lessons learned (Phase 1–2, preliminary)

1. A valid **minimal baseline** and fixed **local split** are prerequisites for fair comparisons.  
2. **Prompts and budgets** come before LoRA; an oversized per-task budget is an easy failure mode.  
3. Retrieval for this competition means **graph/embedding tools**, not Wikipedia-style RAG.  
4. Multi-agent (read-only analyzer + coder) is a deliberate Phase 2 track, not a Phase 1 requirement.  
5. Course credit needs **Kaggle uploads + documented scores**, not only local folders.

*Expand this list in Phase 4 once Kaggle scores and merge results exist.*

---

## 11. Future work

*Fill and refine this section when the project is complete (Phase 4–5). Starter directions based on Phase 1–2:*

| Direction | Why it matters | Status |
|---|---|---|
| Merge best Phase 2 pieces into one agent | Combine winning prompt + retrieval + multi-agent knobs | Phase 3 |
| Error analysis on failed tasks | Localization vs bad edit vs test fail | After scores |
| Train LoRA adapters (if loop plateaus) | PEFT on trajectories once baseline tools are stable | Optional |
| Tighter eval budgets / sampling | Squeeze more tasks into the 12 h window | After LB feedback |
| Stronger verify-before-submit policy | Reduce patches that fail hidden tests | Phase 3–4 |
| Member architecture variants (2–3 each) | Course requirement; explore alternate tool mixes | Ongoing |
| Continue Kaggle iteration past course cutoff | Competition may stay open; course grade uses Dec 2 cutoff | Optional |

**After project done — complete here:**

1. What we would try next with more compute / time:  
   _TBD_
2. What we would not repeat:  
   _TBD_
3. Open questions left by the final leaderboard score:  
   _TBD_

---

## 12. Status through Phase 2

| Phase | Local work | Status | Pending |
|---|---|---|---|
| 0 Proposal | Abstract + PDF archived | Done | — |
| 1 Setup + baseline | Notes, data, split, `phase1_baseline/` | Local done | **Kaggle baseline by Nov 1** |
| 2 Experiments | Three strategies + budgets + failed approach + LoRA scaffold | Local done | **Kaggle submits Nov 2 / 9 / 15 + scores** |
| 3–5 | Merge, report polish, present | Not started | After scores |

---

## 13. Contribution table

| Member | Responsibilities | Work completed |
|---|---|---|
| Ameya Satish Khond | Pod B — prompting and reasoning scaffolds; Kaggle submissions and tracking |  |
| Centhurvelan Ramalingam Sakthivel | Pod A — environment/harness and baseline agent; coordination |  |
| Naga Sai Haritha Gottumukkala | Pod B — prompting and reasoning scaffolds; Kaggle submissions and tracking |  |
| Prathmesh Mankar | Pod D — LoRA fine-tuning; final report and presentation |  |
| Rajesh Paruchuri | Pod C — repository retrieval and tool design; experiment log |  |
| Ritika Mukesh Neema | Pod C — repository retrieval and tool design; experiment log | Created Kaggle team (Data266-group4); fixed submission access; submitted baseline (0.12) and prompting v1; `submit.sh`; offline localization-accuracy experiment (`experiments/retrieval/`) |
| Sneha Singh | Pod A — environment/harness and baseline agent; coordination | Repo structure and docs; selective data download and 97/32 split; baseline, prompting v1, retrieval v1 and multi-agent v1 agent configs; budget variants; LoRA scaffold; failed-approach write-up; Phase 2 research brief; report draft through Phase 2 |
| Tejas Nandkishor Sawant | Pod D — LoRA fine-tuning; final report and presentation |  |

*Pods changed from the proposal on 2026-10-28: Sneha moved from Pod D to Pod A after building the environment, data split and baseline; Tejas moved from Pod A to Pod D.*

*(Fill as members claim architectures / submits — see `logs/experiments/member_architectures.md`.)*

---

## 14. References

[1] Google / Kaggle, “The Gemma 4 Developer Agent,” competition page.  
https://www.kaggle.com/competitions/gemma-4-developer-agent  

[2] Kaggle, Gemma 4 Developer Agent — Data.  
https://www.kaggle.com/competitions/gemma-4-developer-agent/data  

[3] Kaggle, Gemma 4 Developer Agent — Rules / model constraints.  
https://www.kaggle.com/competitions/gemma-4-developer-agent/rules  

[4] Google, Gemma 4 model card / QAT variants (competition-required checkpoint `gemma-4-31b-it-qat-w4a16-ct`).  

[5] Google, Agent Development Kit (ADK) documentation.  

[6] C. E. Jimenez et al., “SWE-bench: Can Language Models Resolve Real-World GitHub Issues?” ICLR, 2024.  

[7] J. Yang et al., “SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering,” NeurIPS, 2024.  

[8] S. Yao et al., “ReAct: Synergizing Reasoning and Acting in Language Models,” ICLR, 2023.  

[9] E. J. Hu et al., “LoRA: Low-Rank Adaptation of Large Language Models,” ICLR, 2022.  

[10] A. Paszke et al., “PyTorch: An Imperative Style, High-Performance Deep Learning Library,” NeurIPS, 2019.  

[11] Hugging Face, Transformers and PEFT libraries.  

[12] P. Lewis et al., “Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks,” NeurIPS, 2020. *(Contrast: we use competition code graphs/embeddings, not open-domain RAG.)*  

[13] Group 4, “DATA 266 Project Proposal,” Fall 2026. [`reference_docs/proposal/DATA266_Project_Proposal.pdf`](../reference_docs/proposal/DATA266_Project_Proposal.pdf)  

[14] DATA 266, “Group Project: Active Kaggle Competition,” Fall 2026. [`reference_docs/DATA_266_Group_Project_Fall_2026.pdf`](../reference_docs/DATA_266_Group_Project_Fall_2026.pdf)  

[15] Group 4 internal notes: [`reference_docs/phase2_research_brief.md`](../reference_docs/phase2_research_brief.md), [`logs/experiments/failed_approach.md`](../logs/experiments/failed_approach.md).

---

*Report body through Phase 2 (local). Update §8 Results and §12 Contributions after each Kaggle score.*
