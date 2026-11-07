# Retrieval-Guided, Tool-Using Software Agents on Gemma 4:  
A Controlled Study of Prompting, Navigation, and Multi-Agent Strategies

**DATA 266 — Generative AI · Fall 2026 · San José State University**  
**Group 4:** Ameya Satish Khond, Centhurvelan Ramalingam Sakthivel, Naga Sai Haritha Gottumukkala, Prathmesh Mankar, Rajesh Paruchuri, Ritika Mukesh Neema, Sneha Singh, Tejas Nandkishor Sawant  

**Competition:** [Google — The Gemma 4 Developer Agent](https://www.kaggle.com/competitions/gemma-4-developer-agent)  
**Repo:** [data266-gemma4-agent](https://github.com/RitikaMNeema/data266-gemma4-agent)  
**Live status:** [`GROUP_STATUS.md`](../GROUP_STATUS.md) · **Plan:** [`PROJECT_PLAN.md`](../PROJECT_PLAN.md)

**Report layout:** matches the course Group Project Report requirements — (1) Introduction / literature / related work, (2) Data exploration & processing / problem formulation & model selection, (3) Evaluation / result analysis / visualization.

---

## Abstract

We enter the Gemma 4 Developer Agent competition on Kaggle, where an autonomous agent must navigate a frozen Python repository, reason about a GitHub-style issue, and produce a patch that passes hidden validation tests. Using the required Gemma 4 quantized instruction model and Google’s Agent Development Kit (ADK), we build a reproducible agent pipeline and improve it through controlled experiments. Phase 1 establishes a minimal single-agent baseline (simple prompt + core harness tools) and a fixed local validation split (97 train / 32 val). Phase 2 scores: prompting **0.06**; fast_v1 **0.12**; fast_v2 **0.08**; fast_v3 / fast_v4 **0.13** (LB best); retrieval_v2 **0.12** (no lift). Fast_v5 (correctness gate) remains dry-run only (4/5; 14371 still open). Multi-agent is a cleaned role-split scaffold. Dry-run ≠ LB (notebook chase/inject does not ship in the zip). Budget failures and the 0.06 prompting submit are documented. LoRA is deferred. This report covers work through early Phase 2; Phase 3–5 will merge the best components and fill final results.

**Index terms:** software engineering agents, large language models, code retrieval, multi-agent systems, Kaggle, Gemma 4

---

# 1. Introduction / Literature Review / Related Work

## 1.1 Introduction and problem

Software-engineering benchmarks such as SWE-bench ask models to localize bugs and edit real repositories under test constraints. The Gemma 4 Developer Agent competition packages this setting on Kaggle: given an issue and a frozen repo, a Gemma 4 agent must use harness tools, edit code, and submit a patch that is graded PASS/FAIL after hidden tests. The official metric is the **percentage of issues resolved**.

Our objective is to (1) ship a valid baseline early, (2) improve resolve rate with controlled changes to prompts, retrieval, and agent structure, and (3) document what helps versus what does not. We use one fixed architecture for the project—an optional read-only **analyzer** and a **coder** that owns edits—and implement pieces of it across phases rather than redesigning later.

| Goal | How we address it |
|---|---|
| Understand the competition | Task, metric, zip submission format, model/tool constraints (G.1) |
| Establish a valid baseline | Minimal ADK agent → `kaggle_submissions/phase1_baseline/` (G.2) |
| Improve beyond baseline | ≥2 controlled strategies with logged changes (G.3) |
| Track Kaggle performance | Regular submits, score log, screenshots (G.4) |
| Document failure | Ineffective 8-minute budget written up (G.3) |
| Deliver report + presentation | This document + Phase 5 slides |

**Team milestones (from proposal):** baseline submitted by Nov 1, 2026; Phase 2 experiments Nov 2–15; merge Nov 16–25; final package by Dec 2, 2026.

### Competition understanding (G.1)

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

Notes: [`reference_docs/competition_notes.md`](../reference_docs/competition_notes.md)

## 1.2 Literature review and related work

We situate the Gemma 4 Developer Agent against standard software-engineering agent literature and note where our Phase 1–2 agents follow or diverge from each idea.

| Paper / idea | How it relates to our agents |
|---|---|
| SWE-bench [6] | Same task shape: GitHub-style issue + frozen repo + hidden tests. Our competition metric is **% issues resolved**. |
| SWE-agent [7] | Tool loop (read / edit / run / submit). Our baseline and fast agents use the same ACI pattern on the required Gemma 4 model and Google ADK. |
| ReAct [8] | Plan–act–verify prompting. We tried this in `phase2_prompting_v1` (**0.06**), which underperformed the short fast loop (**0.13**). |
| RAG / retrieval [12] | Classic RAG retrieves documents. We used competition **code graphs + embeddings** in `phase2_retrieval_v2` (**0.12**), with no lift over fast_v3/v4 (**0.13**). |
| Multi-agent | Read-only analyzer + coder split in `phase2_multagent_v1` (built; dry-run pending). Role separation is an optional Phase 2 track. |
| LoRA [9] | Deferred. Scaffold only in `experiments/lora/` until the agent loop plateaus on the leaderboard. |

Full citations appear in §4 References.

---

# 2. Data Exploration and Processing / Problem Formulation and Model Selection

## 2.1 Data exploration and processing

### Dataset

The public development set provides `tasks.jsonl`, code graphs, embeddings, wheels, and a sample agent. Full competition assets are about **~20–21 GB** (including `snapshots/`). **Team standard:** selective download into `data/raw/` (~**880 MB**), skipping `snapshots/`. Data are gitignored; see README §2.4.

### Exploration (public 129 tasks)

From `notebooks/group4_gemma4_agent.ipynb` (task-id repo buckets):

| Repo | Count |
|---|---|
| FastAPI | 67 |
| Rich | 48 |
| Requests | 13 |
| HTTPX | 1 |
| **Total** | **129** |

### Processing notes (what applies / does not)

| Step | Status for this project | What we did |
|---|---|---|
| Data sources | Applicable | Kaggle competition files: `tasks.jsonl`, graphs, embeddings, wheels |
| Cleansing | **N/A** | Tasks used as published; no missing-value fill, outlier removal, or row drops |
| Transformation / feature engineering | **N/A** | No tabular features. Graphs and 256-d embeddings are competition-provided |
| Validation split | Applicable | Fixed local split for fair agent comparison (not leaderboard scoring) |
| Visualization (data) | Applicable | Repo-count table above |

### Local validation split

| Split | Count | Seed |
|---|---|---|
| Train | 97 | 42 |
| Val | 32 | 42 |

Path: [`data/splits/local_split.json`](../data/splits/local_split.json)

### Stack

- **Model:** Gemma 4 31B IT QAT (competition-required)  
- **Framework:** Google ADK / YAML agent configs  
- **Repo layout:** submit folders under `kaggle_submissions/`; extras under `experiments/`  
- **Logging:** `logs/experiments/experiment_log.csv`

## 2.2 Problem formulation

**Problem.** Build an autonomous software-engineering agent that, for each issue, localizes the bug in a frozen Python repo, applies a minimal patch, and passes hidden pytest grading.

**Constraints that shape the formulation.**

- One allowed model family (Gemma 4 QAT); we use `gemma-4-31b-it-qat-w4a16-ct` on every agent / sub-agent.
- Submit a **zip** of agent configs (`agent.yaml` at archive root), not a CSV of predictions.
- ~12 h total compute → about **5–6 min/task**; **1 Kaggle submit / day**.
- Tools limited to the harness + declared AgentTools; sandbox is offline.

**Design rules (fixed architecture).** Diagram: [`reference_docs/architecture.svg`](../reference_docs/architecture.svg).

| Rule | Detail |
|---|---|
| Same model | Gemma 4 QAT on every agent / sub-agent |
| Analyzer | Read-only — no `edit_file` / `write_file` / `submit_patch` |
| Coder | Owns edits + `submit_patch` |
| Workflow | localize → reproduce → minimal patch → short verify → submit |
| Retrieval | Competition graph tools + embeddings (not Wikipedia RAG) |
| Budget | ~5 min/task · ~24–28 tool calls (protect the 12 h window) |
| LoRA | Optional / last — only after prompt + tools plateau **and** Kaggle scores exist |

## 2.3 Model selection (agent / strategy selection)

**Classical model selection does not apply.** The base LLM is competition-required; we did not compare Gemma vs other LLMs or train a new backbone.

What we *select* and justify are **agent strategies** (prompt, tool set, budget, retrieval, multi-agent). Research before coding: [`reference_docs/phase2_research_brief.md`](../reference_docs/phase2_research_brief.md).

### Phase 1 — Baseline (G.2)

Minimal single-agent baseline: simple system prompt, core file/search/edit tools, no graph retrieval, no LoRA. Compared against the official sample in [`reference_docs/baseline_vs_sample.md`](../reference_docs/baseline_vs_sample.md).

| Artifact | Path |
|---|---|
| Dev source | `agent/baseline/` |
| Submit folder | `kaggle_submissions/phase1_baseline/` |
| Kaggle score | **0.12** (Oct 27, ref 57713680) |

### Phase 2 — Strategy overview (G.3)

| Strategy | Submit folder | What changed vs baseline | Result |
|---|---|---|---|
| Prompting v1 | `phase2_prompting_v1/` | Plan–act–verify prompt; ~5 min / ~28 calls | **0.06** — do not resubmit |
| Fast v1 | `phase2_fast_v1/` | Short loop, one targeted test, thinking 512 | **0.12** (tied baseline) |
| Fast v2 | `phase2_fast_v2/` | Tool calls 30→**15**; submit by call 12 | **0.08** — do not resubmit |
| Fast v3 | `phase2_fast_v3/` | Session 5→**6** min | **0.13** (ref 57859685) |
| Fast v4 | `phase2_fast_v4/` | No `write_file`; alias/may_v1 prompt | **0.13** (tied v3) |
| Fast v5 | `phase2_fast_v5/` | 4-file HARD STOP + `field_alias`; think 256 | Dry-run 4/5; not uploaded |
| Retrieval v2 | `phase2_retrieval_v2/` | Graph tools + cookbook A/C/D | **0.12** (ref 58038995); no lift |
| Multi-agent v1 | `phase2_multagent_v1/` | Analyzer + coder via `agent_tool` | Role-split cleaned; dry-run pending |
| Budget 8m | `experiments/budgets/eval_8m_32.yaml` | Too long per task | Not submitted; failed approach |
| LoRA | `experiments/lora/` | Scaffold only | Deferred |

**Justification summary.** We change **one knob per submit**. The short fast loop with a 6-minute session is the current best. Heavy ReAct-style prompting and a 15-call cap hurt. Graph retrieval did not beat the fast loop on the public LB. Multi-agent and fast_v5 remain candidates only if dry-runs clearly beat **0.13**.

### Strategy details

**Prompting v1.** Plan before every call, reproduce the bug, avoid `tests/`. Scored **0.06** (negative result).

**Fast v1–v4.** Six tools; short localize → edit → verify → submit loop. v1 tied baseline (**0.12**). v2’s 15-call cap scored **0.08**. v3’s 6-minute session scored **0.13**. v4 dropped `write_file` and tied **0.13**.

**Fast v5 (dry-run).** HARD STOP if fewer than 4 changed files; Path C `field_alias`. Upload only if 14371 PASS.

**Retrieval v2.** Code-graph lookup + cookbooks (not document RAG). LB **0.12**; no lift vs fast **0.13**.

**Multi-agent v1.** Owner: Rajesh Paruchuri. Kaggle upload: Sneha Singh (access issue). Read-only analyzer + coder; dry-run pending.

**LoRA.** Deferred until the tool loop plateaus with Kaggle numbers.

**Failed approach (required).** 8-minute per-task budget (`eval_8m_32.yaml`) risks exhausting the ~12 h window. Prefer ~5 min / ~24–28 calls. Full write-up: [`logs/experiments/failed_approach.md`](../logs/experiments/failed_approach.md).

---

# 3. Evaluation, Result Analysis, and Visualization

## 3.1 Evaluation protocol

| Item | Detail |
|---|---|
| **Official metric** | % of issues resolved (PASS/FAIL after patch apply + hidden pytest) |
| **Official scoring** | Kaggle scores the uploaded agent **zip** |
| **Local check** | Fixed 97/32 split + 5-task dry-run notebooks (dry-run ≠ LB) |
| **Tracking** | `logs/experiments/experiment_log.csv`, `performance_over_time.md`, `strategy_comparison.md` |

Leaderboard best so far: **0.13** (fast_v3 = fast_v4). Kaggle keeps the best public score.

## 3.2 Results (through Phase 2)

| Date | Folder submitted | Kaggle score | Public LB | Evidence |
|---|---|---|---|---|
| Oct 27 | `phase1_baseline/` | **0.12** | first score | `evidence/kaggle_submissions_all_nov4.webp` |
| Oct 28 | `phase2_prompting_v1/` | **0.06** | did not replace 0.12 | same |
| Oct 29–30 | `phase2_fast_v1/` | **0.12** | tied (ref 57789284) | same |
| Oct 30 | `phase2_fast_v2/` | **0.08** | did not replace 0.12 (ref 57823607) | same |
| Oct 31 | `phase2_fast_v3/` | **0.13** | new best (ref 57859685; scored Nov 2) | same |
| Nov 2 | `phase2_fast_v4/` | **0.13** | tied v3 (scored Nov 3) | same |
| hold | `phase2_fast_v5/` | dry-run 4/5 | not uploaded | — |
| Nov 5–6 | `phase2_retrieval_v2/` | **0.12** | ref 58038995 | no lift vs 0.13 |
| hold | `phase2_multagent_v1/` | — | dry-run pending | — |

### Result visualization (score deltas vs baseline)

| Strategy | vs baseline 0.12 |
|---|---|
| Prompting v1 | **−0.06** |
| Fast v1 | **0** |
| Fast v2 | **−0.04** |
| Fast v3 | **+0.01** |
| Fast v4 | **+0.01** (tied v3) |
| Retrieval v2 | **0** (tied baseline; −0.01 vs fast) |
| Fast v5 / multi-agent | *lab only — not on LB* |

Evidence screenshot (submissions through early Nov): [`kaggle_submissions/evidence/kaggle_submissions_all_nov4.webp`](../kaggle_submissions/evidence/kaggle_submissions_all_nov4.webp). A dedicated screenshot for retrieval **0.12** is still pending in `EVIDENCE_TODO.md`.

## 3.3 Result analysis

1. **Budget and loop length dominate.** Extending session time 5→6 minutes produced the only LB lift (+0.01). An 8-minute budget was rejected as unsafe for the wall-clock window.
2. **Heavy planning prompts hurt.** ReAct-style plan–act–verify scored **0.06**.
3. **Over-tight tool caps hurt.** Cutting to 15 tool calls scored **0.08**.
4. **Retrieval did not lift LB.** Graph tools + cookbooks scored **0.12** vs fast **0.13**.
5. **Dry-run ≠ leaderboard.** Notebook chase/inject fixes do not ship in the zip.
6. **Error taxonomy (Phase 3).** Template ready in [`logs/experiments/error_analysis.md`](../logs/experiments/error_analysis.md); populate with failed-task traces during merge.

### Challenges (so far)

| Challenge | Mitigation |
|---|---|
| ~12 h wall-clock across many tasks | Cap ~5 min/task; avoid 8-minute eval |
| Truncated tool stdout | Prefer short pytest / `tail`; small `read_file` windows |
| Localization under limited context | Fast loop first; graph/analyzer only after LB rises |
| Large data footprint (~20–21 GB full) | Selective ~880 MB; skip `snapshots/` |
| 1 submit / day | One controlled change per upload |
| LoRA compute vs course timeline | Scaffold only; train only if needed after scores |

### Lessons learned (preliminary)

1. A valid **minimal baseline** and fixed **local split** are prerequisites for fair comparisons.  
2. **Prompts and budgets** come before LoRA; an oversized per-task budget is an easy failure mode.  
3. Retrieval here means **graph/embedding tools**, not Wikipedia-style RAG.  
4. Multi-agent (analyzer + coder) is a Phase 2 track, not a Phase 1 requirement.  
5. Course credit needs **Kaggle uploads + documented scores**, not only local folders.

## 3.4 Status, future work, and contributions

### Status through Phase 2

| Phase | Local work | Status | Pending |
|---|---|---|---|
| 0 Proposal | Abstract + PDF archived | Done | — |
| 1 Setup + baseline | Notes, data, split, `phase1_baseline/` | Scored **0.12** | — |
| 2 Experiments | Prompting 0.06; fast 0.12/0.08; v3=v4=**0.13**; retrieval **0.12** | Need lift above 0.13 | fast_v5 / multi dry-runs |
| 3–5 | Merge, report polish, present | In progress | Final LB + presentation |

### Future work

| Direction | Why it matters | Status |
|---|---|---|
| Merge best Phase 2 pieces into one agent | Combine winning prompt + retrieval + multi-agent knobs | Phase 3 |
| Error analysis on failed tasks | Localization vs bad edit vs test fail | After more traces |
| Train LoRA adapters (if loop plateaus) | PEFT once tools are stable | Optional |
| Stronger verify-before-submit policy | Reduce patches that fail hidden tests | Phase 3–4 |
| Presentation slides | Canvas presentation rubric (70 pts) | Phase 5 |

**After project done — complete here:**

1. What we would try next with more compute / time: _TBD_  
2. What we would not repeat: _TBD_  
3. Open questions left by the final leaderboard score: _TBD_

### Contribution table

| Member | Responsibilities | Work completed |
|---|---|---|
| Ameya Satish Khond | | |
| Centhurvelan Ramalingam Sakthivel | | |
| Naga Sai Haritha Gottumukkala | | |
| Prathmesh Mankar | | |
| Rajesh Paruchuri | Multi-agent architecture design (Analyzer + Coder) | Owner / built `phase2_multagent_v1/` (multi-agent role-split). Kaggle dry-run/upload run by Sneha Singh because Rajesh had an access issue. |
| Ritika Mukesh Neema | | |
| Sneha Singh | Phase 1 baseline; Phase 2 prompting + fast-loop + retrieval architectures; experiment logging; report; Kaggle dry-runs/submits | **Built:** `phase1_baseline/` (**0.12**); `phase2_prompting_v1/` (0.06); `phase2_fast_v1`–`v4` (current LB best **0.13** on v3/v4); `phase2_fast_v5/` (correctness gate; shared dry-run with Ritika); `phase2_retrieval_v2/` (**0.12**); budget variants + failed-approach write-up (`experiments/budgets/`, `failed_approach.md`). **Ops:** primary `gemma-notebook` dry-runs; Kaggle zip submits for fast_v1–v4 + retrieval_v2; runs/uploads `phase2_multagent_v1/` for Rajesh (access issue). **Docs:** authored / restructured `reports/report.md` (Canvas layout, Related work); Phase 2 notebook sections; score/status sync across README, `GROUP_STATUS`, evidence. Architectures claimed in `member_architectures.md`: CoT prompting, fast-loop budget tuning, correctness gate, graph retrieval. |
| Tejas Nandkishor Sawant | | |

*(Fill as members claim architectures / submits — see `logs/experiments/member_architectures.md`.)*

---

# 4. References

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

*Report structured for the Canvas Group Project Report (codes + report, 50 pts). Update §3 after each new Kaggle score; complete Future work TBDs in Phase 4–5.*
