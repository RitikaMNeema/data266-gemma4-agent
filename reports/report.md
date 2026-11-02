# Retrieval-Guided, Tool-Using Software Agents on Gemma 4:  
A Controlled Study of Prompting, Navigation, and Multi-Agent Strategies

**DATA 266 — Generative AI · Fall 2026 · San José State University**  
**Group 4:** Ameya Satish Khond, Centhurvelan Ramalingam Sakthivel, Naga Sai Haritha Gottumukkala, Prathmesh Mankar, Rajesh Paruchuri, Ritika Mukesh Neema, Sneha Singh, Tejas Nandkishor Sawant  

**Competition:** [Google — The Gemma 4 Developer Agent](https://www.kaggle.com/competitions/gemma-4-developer-agent)  
**Repo:** [data266-gemma4-agent](https://github.com/RitikaMNeema/data266-gemma4-agent)  
**Live status:** [`GROUP_STATUS.md`](../GROUP_STATUS.md) · **Plan:** [`PROJECT_PLAN.md`](../PROJECT_PLAN.md)

---

## Abstract

We enter the Gemma 4 Developer Agent competition on Kaggle, where an autonomous agent must navigate a frozen Python repository, reason about a GitHub-style issue, and produce a patch that passes hidden validation tests. Using the required Gemma 4 quantized instruction model and Google’s Agent Development Kit (ADK), we build a reproducible agent pipeline and improve it through controlled experiments. Phase 1 establishes a minimal single-agent baseline (simple prompt + core harness tools) and a fixed local validation split (97 train / 32 val). Phase 2 has a fast-agent line through v4. Prompting scored 0.06. Fast_v1 scored 0.12 (tied baseline). Fast_v2 (15-call cap) scored 0.08. Fast_v3 (6 min) was submitted (ref 57859685). Fast_v4 (no write_file; alias/may_v1 prompt) cleared a 5-task dry-run at 3/5 PASS on Nov 1 and is today’s LB zip; hard-task chase notebooks later cleared 14371/14186 (notebook-only). Leaderboard best remains 0.12 until v4 scores. Retrieval and multi-agent stay on hold until a score rises above 0.12. Budget tuning and failed approaches (8-minute budget; the 0.06 prompting submit) are documented. LoRA is deferred. This report covers work through Phase 2; Phase 3–5 will merge the best components, complete error analysis, and fill final results.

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
| `baseline_v1` | Oct 27 | **0.12** | ref 57713680. Leaderboard best. |

---

## 7. Phase 2 — Methods and experiments (G.3)

Research before coding: [`reference_docs/phase2_research_brief.md`](../reference_docs/phase2_research_brief.md).  
Phase 2 fast line through v4. Scored so far: prompting 0.06, fast_v1 0.12, fast_v2 0.08. Fast_v4 is the next LB candidate after a 3/5 dry-run. Retrieval and multi-agent are rewritten and held.

### 7.1 Strategy overview

| Strategy | Submit folder | What changed vs baseline | Expected benefit |
|---|---|---|---|
| Prompting v1 | `kaggle_submissions/phase2_prompting_v1/` | Plan–act–verify prompt; ~5 min / ~28 calls | Scored **0.06**. Do not resubmit. |
| Fast v1 | `kaggle_submissions/phase2_fast_v1/` | Short loop, one targeted test, thinking budget 512 | Scored **0.12** (tied baseline). |
| Fast v2 | `kaggle_submissions/phase2_fast_v2/` | Same as fast_v1; tool calls 30→**15**; submit by call 12 | Scored **0.08**. Do not resubmit. |
| Fast v3 | `kaggle_submissions/phase2_fast_v3/` | Same as fast_v1; session 5→6 min | Submitted Oct 31. Ref 57859685. |
| Fast v4 | `kaggle_submissions/phase2_fast_v4/` | No write_file; alias/may_v1 prompt; dry-run env fixed | Dry-run **3/5 PASS** (Nov 1). **Today’s LB zip.** |
| Retrieval v1 | `kaggle_submissions/phase2_retrieval_v1/` | Fast loop + one symbol search. Rewritten Oct 29. | Hold until score > 0.12. |
| Multi-agent v1 | `kaggle_submissions/phase2_multagent_v1/` | Analyzer once, no shell; coder on the fast loop. Rewritten Oct 29. | Hold. |
| Budget variants | `experiments/budgets/` | 4m/5m/8m configs | Protect wall-clock; tune one knob |
| LoRA (deferred) | `experiments/lora/` | Scaffold only | Train later if loop plateaus |

Do not resubmit prompting (0.06), fast_v1 (0.12), fast_v2 (0.08), or fast_v3. Submit fast_v4 next. Retrieval and multi-agent only if a score rises above 0.12.

### 7.2 Prompting (scored)

The submitted prompt told the model to plan before every call, reproduce the bug, and avoid `tests/`. It scored **0.06**. That folder is the negative result.

### 7.2b Fast agent v1 (scored)

`phase2_fast_v1` used six tools and the baseline budget (5 minutes, 30 calls, 40 turns). Thinking budget 512. Scored **0.12** — tied the baseline, no gain.

### 7.2c Fast agent v2 (scored)

Same agent as fast_v1. One knob: `max_tool_calls` 30→**15**, and the prompt requires `submit_patch` by call 12. Scored **0.08** (ref 57823607). Worse than 0.12. Do not resubmit.

### 7.2d Fast agent v3 (submitted)

Same agent as fast_v1. One knob: session time 5→6 minutes. Submitted Oct 31 (ref 57859685). Do not re-upload.

### 7.2e Fast agent v4 (next submit)

Dropped `write_file` (stops scratch-file pollution via `git add -N`). Harness-aligned prompt (hidden F2P tests, `/tmp` only). Local 5-task dry-run after fixing subprocess verify (`dirty_equals` + Starlette 0.x inject): gold controls OK, **3/5 PASS**, 5/5 clean. Folder: `phase2_fast_v4/`. Dry-run notebook: `notebooks/group4_kaggle_5task_dryrun.ipynb`.

### 7.3 Retrieval (rewritten, not yet submitted)

Same fast loop, plus one `search_similar_code` call on the symbol name. `get_code_neighbors` is only for a wrong first hit. This is code-graph lookup, not document RAG.

### 7.4 Multi-agent (rewritten, not yet submitted)

The analyzer is read-only and has no shell. The coder calls it once, then edits, runs one test, and submits. Graph tools sit on the analyzer only.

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

Leaderboard best remains **0.12**. Kaggle keeps the best public score.

| Date | Folder submitted | Kaggle score | Public LB | Evidence |
|---|---|---|---|---|
| Oct 27 | `phase1_baseline/` | **0.12** | best | `evidence/phase1_baseline.png` |
| Oct 28 | `phase2_prompting_v1/` | **0.06** | did not replace 0.12 | `evidence/phase2_prompting_v1.png` |
| Oct 29–30 | `phase2_fast_v1/` | **0.12** | tied (ref 57789284) | `evidence/phase2_fast_v1.png` |
| Oct 30 | `phase2_fast_v2/` | **0.08** | did not replace 0.12 (ref 57823607) | `evidence/phase2_fast_v2.png` |
| Oct 31 | `phase2_fast_v3/` | (check Submissions) | ref 57859685 | `evidence/phase2_fast_v3.png` |
| today | `phase2_fast_v4/` | | dry-run 3/5 PASS Nov 1; chase 14371/14186 notebook PASS | `evidence/phase2_fast_v4.png` |
| hold | `phase2_retrieval_v1/` | | | `evidence/phase2_retrieval_v1.png` |
| hold | `phase2_multagent_v1/` | | | `evidence/phase2_multagent_v1.png` |

| Strategy | vs baseline |
|---|---|
| Prompting v1 | **−0.06** (0.06 vs 0.12) |
| Fast v1 | **0** (0.12 vs 0.12) |
| Fast v2 | **−0.04** (0.08 vs 0.12) |
| Fast v3 | submitted |
| Fast v4 | dry-run ready; LB pending |
| Retrieval v1 | *held* |
| Multi-agent v1 | *held* |

Tracking: [`logs/experiments/experiment_log.csv`](../logs/experiments/experiment_log.csv) · [`logs/experiments/performance_over_time.md`](../logs/experiments/performance_over_time.md) · comparison table: [`logs/experiments/strategy_comparison.md`](../logs/experiments/strategy_comparison.md)

---

## 9. Challenges and resources (so far)

| Challenge | Mitigation (Phase 1–2) |
|---|---|
| ~12 h wall-clock across many tasks | Cap ~5 min/task; avoid 8-minute eval |
| Truncated tool stdout | Prefer short pytest / `tail`; small `read_file` windows |
| Localization under limited context | Fast loop first; graph search and analyzer only after that score rises |
| Large data footprint (~20–21 GB full) | Selective ~880 MB download; skip `snapshots/` |
| 1 submit / day | Five Phase 2 folders. Today: `phase2_fast_v2` (15-call cap) |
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
| 1 Setup + baseline | Notes, data, split, `phase1_baseline/` | Scored **0.12** | Screenshot |
| 2 Experiments | Prompting **0.06**; fast_v1 **0.12**; fast_v2 **0.08**; fast_v3 pending | Wait for fast_v3 (ref 57859685) | Hold retrieval and multi-agent |
| 3–5 | Merge, report polish, present | Not started | After scores |

---

## 13. Contribution table

| Member | Responsibilities | Work completed |
|---|---|---|
| Ameya Satish Khond | | |
| Centhurvelan Ramalingam Sakthivel | | |
| Naga Sai Haritha Gottumukkala | | |
| Prathmesh Mankar | | |
| Rajesh Paruchuri | | |
| Ritika Mukesh Neema | | |
| Sneha Singh | Multi-agent architecture design + retrieval agent + report writing | Built multi-agent Analyzer+Coder (`phase2_multagent_v1/`) and retrieval agent with graph tools (`phase2_retrieval_v1/`); authored report outline + Future Work section; notebook Phase 2 sections |
| Tejas Nandkishor Sawant | | |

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
