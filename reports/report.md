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

We enter the Gemma 4 Developer Agent competition on Kaggle, where an autonomous agent must navigate a frozen Python repository, reason about a GitHub-style issue, and produce a patch that passes hidden validation tests. Using the required Gemma 4 quantized instruction model and Google’s Agent Development Kit (ADK), we build a reproducible agent pipeline and improve it through controlled experiments. Phase 1 establishes a minimal single-agent baseline (simple prompt + core harness tools) and a fixed local validation split (97 train / 32 val). Official leaderboard scores range from **0.06** to the current team high **0.18** for `phase2_ameya_budgetfit_v3`, compared with the **0.12** baseline. Separately, Naga evaluated self-check and revert-and-retry designs in four paired, four-task smoke runs and completed a strict six-batch, 17-task local evaluation of Revert-and-Retry v2 against `phase2_fast_v3`; these are not leaderboard scores. The final aggregate contained 34 task-arm sessions and zero infrastructure errors: fast_v3 resolved **9/17 (52.9%)**, while v2 resolved **5/17 (29.4%)**, with exact paired p=**0.125**. No genuine failure-triggered retry activated, so the mechanism's recovery benefit remains unobserved. Dry-run, smoke, local aggregate, and official leaderboard evidence are kept distinct. Final team selection, leaderboard submission, report completion, and presentation remain pending.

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
| Deliver final report | This document (Phase 4 package) |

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
| Multi-agent | `phase2_multagent_v1` — LB-safe single coder (fast_v4 alias/may_v1; analyzer removed). Scored **0.08** (below fast **0.13**). |
| LoRA [9] | `phase2_lora_v1` traj short PEFT (`main_lora`, r=16). Timeout at 7m/40 (ref 58114338); scored **0.10** at 5m/30 (ref 58147267). No lift vs fast **0.13**. |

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
| LoRA | Tried after prompt/tools plateau; LB **0.10** (no lift). Do not resubmit. |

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

| Strategy | Architecture | Submit folder | What changed vs baseline | Result |
| --- | --- | --- | --- | --- |
| Prompting v1 | Structured CoT | `phase2_prompting_v1/` | Plan–act–verify prompt; ~5 min / ~28 calls | **0.06** — do not resubmit |
| Fast v1 | Fast loop | `phase2_fast_v1/` | Short loop, one targeted test, thinking 512 | **0.12** (tied baseline) |
| Fast v2 | Fast loop | `phase2_fast_v2/` | Tool calls 30→**15**; submit by call 12 | **0.08** — do not resubmit |
| Fast v3 | Fast loop | `phase2_fast_v3/` | Session 5→**6** min | **0.13** (ref 57859685) |
| Fast v4 | Fast loop | `phase2_fast_v4/` | No `write_file`; alias/may_v1 prompt | **0.13** (tied v3) |
| Retrieval v2 | Graph retrieval | `phase2_retrieval_v2/` | Graph tools + cookbook A/C/D | **0.12** (ref 58038995); no lift |
| Multi-agent v1 | Multi-agent | `phase2_multagent_v1/` | LB-safe single coder (fast_v4 checklists; no analyzer in zip) | **0.08** (below fast 0.13) |
| LoRA v1 | LoRA | `phase2_lora_v1/` | Traj short LoRA r16; 5m/30 after 7m timeout | **0.10** (ref 58147267); no lift |
| Budget-Fit v1/v2 | Budget-Fit | `phase2_budgetfit_v1/`, `phase2_budgetfit_v2/` | Think 4096, 8 min / 28 calls; v2 prompt recovery rules | **0.13 / 0.12** |
| Budget-Fit v9 | Budget-Fit + batching | `phase2_budgetfit_v9/` | v2 + one batching/verify-in-call prompt rule | **0.17** (ref 58405808; prior team best) |
| Budget-Fit v10 | Budget-Fit, prompt rewrite | `phase2_budgetfit_v10/` | v9 prompt rewritten: one budget plan, source-only search, no backslash heredocs | **0.17** (ref 58449389); rerun 0.13; same files 0.18 as Ameya v3. **Merged agent** |
| Budget-Fit v11 / v12 / v13 | Budget-Fit + added steps | `phase2_budgetfit_v11/`, `v13/` | v10 + localization rules / broken-call recovery / call-site sweep + compare-with-issue | **0.15 / 0.15** / not submitted (val32 15, 15, 14 of 32) |
| Names-first | Single agent (Ritika arch 1) | `phase2_ritika_names_first_v1/` | fast_v3 + `git grep "(def\|class) NAME"` before keyword search | **0.12** (ref 57992173) |
| Sequential pipeline | `SequentialAgent` (Ritika arch 2) | `phase2_ritika_pipeline_v1/` (+ budget45, v2, v3) | Locator → fixer → reviewer, separate prompts and tools | **0.13** (ref 58212197); budget45 **0.13**; v2 **0.01** |
| Parallel ensemble | `ParallelAgent` → fixer (Ritika arch 3) | `phase2_ritika_ensemble_v1/` | Three read-only locators (names, grep, graph) vote; one fixer | **0.10** (ref 58246143) |
| Ameya Budget-Fit v1/v2/v3 | Budget-Fit variants | `phase2_ameya_budgetfit_v1/` → `v3/` | Independent v1; v2 cookbooks/no `write_file`; v3 restored the short v10 recipe | **0.17 / 0.15 / 0.18**; v3 is current team high (ref 58757014) |
| Naga Self-Check | Final diff self-check | `phase2_naga_selfcheck_v1/` | Bounded status/diff review before submit | paired smoke only: historical 3/4 vs 2/4; separate evidence run 2/4 vs 3/4 |
| Naga Revert-and-Retry | Bounded retry | `phase2_naga_revert_retry_v1/`, `phase2_naga_revert_retry_v2/` | Snapshot/test/conditional one-retry workflow; v2 phase ordering and recovery | final local `val18`: v2 5/17 vs fast_v3 9/17; p=0.125; 0 infrastructure errors and 0 genuine retries |
| Budget 8m | Budgets | `experiments/budgets/eval_8m_32.yaml` | Too long per task | Not submitted; failed approach |

**Justification summary.** We change **one knob per submit**. Heavy ReAct-style prompting and a 15-call cap hurt. Graph retrieval, multagent (**0.08**), and LoRA (**0.10**) did not beat the fast loop on the public LB. Budget-Fit v9's batching rule reached **0.17**; Ameya v3 later produced the current team-high official score, **0.18**. Naga's controlled local results do not establish a leaderboard winner; the completed Architecture 2 aggregate was a negative result against fast_v3.

### Strategy details

**Prompting v1.** Plan before every call, reproduce the bug, avoid `tests/`. Scored **0.06** (negative result).

**Fast v1–v4.** Six tools; short localize → edit → verify → submit loop. v1 tied baseline (**0.12**). v2’s 15-call cap scored **0.08**. v3’s 6-minute session scored **0.13**. v4 dropped `write_file` and tied **0.13**.


**Retrieval v2.** Code-graph lookup + cookbooks (not document RAG). LB **0.12**; no lift vs fast **0.13**.

**Multi-agent v1.** Architecture owner: Rajesh Paruchuri. LB zip (Nov 6, Sneha upload): single coder, no analyzer, fast_v4 alias/may_v1 checklists. Scored **0.08**.

**LoRA v1.** Traj short PEFT on competition QAT 31B (`main_lora`, r=16). First LB zip timed out at 7m/40; retry at 5m/30 scored **0.10**. Dry-run GATE_PASS needed notebook gold inject (does not ship). Do not resubmit.

**Ritika Architecture 1 — names-first single agent.** One `LlmAgent` (fast_v3 budget, 6 min / 30 calls, thinking 512). The prompt searches for the code names the issue mentions (`git grep -n -E "(def|class) NAME\b"`) before falling back to keyword grep. Chosen from an offline localization study on 124 public tasks: names-first found the right file at top-1 in 41.9% of tasks, keyword grep 31.5%, embeddings 27.4%. LB **0.12**: better localization alone did not lift the score.

**Ritika Architecture 2 — sequential pipeline.** A `SequentialAgent` with three `LlmAgent` stages that pass results through session state (`output_key`): a read-only **locator** (search tools only, writes `{location}`), a **fixer** (edits, cannot submit, writes `{fix_summary}`), and a **reviewer** (reads both, checks the diff, removes scratch files, submits). Each stage sees only the tools its role needs, so no stage can skip ahead. LB **0.13** (ref 58212197), tied with fast_v3/v4. Variants: a 4.5-minute budget (**0.13**, no change), thinking 2048 (val18 8/17 but 7 empty patches), and a reproduce-first fixer (**0.01**, see failed approaches).

**Ritika Architecture 3 — parallel localization ensemble.** A `SequentialAgent` whose first stage is a `ParallelAgent` of three read-only locators (names-first, keyword grep, graph tools), each writing its own report; a fixer then picks the file the reports agree on, edits and submits. Motivated by the localization study: each method found files the others missed. LB **0.10**. The `ParallelAgent` crashed on one of five dry-run tasks, and capping the locators to avoid it overspent the budget (dry run 2/5).

**Budget-Fit v9 → v10 (Ritika).** Starting from Sneha's Budget-Fit v2 (0.12), v9 added one prompt rule (chain related shell steps in one `run_command`, check an edit in the same call) and scored **0.17**. Traces later showed the rule barely changed behaviour (1.19 → 1.25 shell steps per call), so the jump is best read as a good draw of a solid base. v10 rewrote the prompt around one budget plan (find the code in about 8 calls, first edit by call 12, check and submit by call 20) and also scored **0.17**. It is the merged agent (§3.3).

**Naga Architecture 1 — final diff self-check.** Historical run `20261123T092803Z` scored 3/4 versus fast_v3 2/4 and survives as an executed-notebook-only record. The original raw ZIP was not recoverable. A separate evidence-completion run `20261123T194616Z` used the unchanged candidate, scored 2/4 versus 3/4, and preserved a complete raw ZIP. The second run is not relabelled as evidence from the first.

**Naga Architecture 2 — safe revert-and-retry.** v1 run `20261123T111228Z` scored 1/4 versus fast_v3 3/4. The phase-ordered v2 smoke run `20261123T185407Z` scored 3/4 versus 2/4. The final strict six-batch `val18` aggregate reversed that small-sample impression: v2 scored 5/17 versus fast_v3 9/17, with paired outcomes 5 both-pass, 4 reference-only, 0 candidate-only, and 8 neither (exact two-sided p=0.125). All 34 sessions completed without infrastructure errors. No genuine failure-triggered retry occurred, so the result shows that this deployed v2 package did not improve performance, not whether an activated retry would recover a failure.

**Controlled retry validation.** An isolated temporary Git fixture exercised the frozen snapshot/revert commands and telemetry detector. The 10 existing architecture regressions plus four controlled cases passed (**14/14, zero failures**). The positive fixture followed `snapshot → first edit → issue-matching test failure → revert → revised edit → second test passed → one submission`; the revert restored the target before revision while preserving an unrelated change. Separate fixtures confirmed no retry after a successful first test or an unrelated failure, and rejected a third edit/test as a protocol violation. This is deterministic mechanism evidence, not a genuine Kaggle model-run activation. The unrelated-failure case also exposed that the marker-based `retry_eligible_observed` flag can be true even when no semantic retry is appropriate, so it must not be interpreted as proof that retry should have occurred.

Descriptively, v2 used 17.47 mean tool calls and 204.56 mean wall seconds versus 16.94 calls and 170.54 seconds for fast_v3, produced four empty patches versus two, and hit the tool-call cap once. These observations are consistent with workflow friction but do not prove why individual tasks failed.

**Failed approaches (required).** Full write-up: [`logs/experiments/failed_approach.md`](../logs/experiments/failed_approach.md).
- **LoRA at 7 minutes:** Notebook Timeout (adapters slow inference); at 5 minutes it scored **0.10**.
- **Reproduce-first pipeline (`pipeline_v2`):** **0.01** on the LB after 8/17 locally. Every task wrote and ran the same `/tmp/repro.py`; the likely cause is tasks running concurrently in the scorer and reading each other's script. Lesson: never use a fixed scratch path, and test with tasks in parallel.
- **More thinking at a fixed time limit:** thinking 2048 at 6 minutes produced 7 empty patches on val18; the larger Budget-Fit budget on a 3-stage pipeline averaged 371 s per task and passed fewer tasks (7/17).
- **Adding steps to the best agent:** v11, v12 and v13 each lowered the local score and raised empty patches (5, 4 and 5 versus 1). Traces show the model pulls any "check" step in front of its first edit, even when the prompt places it after.
- **Correction:** the earlier note that an 8-minute budget exhausts the 12 h window did not hold: Budget-Fit runs at 8 minutes (most tasks finish in 2–5) and produced the team's best scores.

---

# 3. Evaluation, Result Analysis, and Visualization

## 3.1 Evaluation protocol

| Item | Detail |
|---|---|
| **Official metric** | % of issues resolved (PASS/FAIL after patch apply + hidden pytest) |
| **Official scoring** | Kaggle scores the uploaded agent **zip** |
| **Local check** | Fixed 97/32 split + 5-task dry-run notebooks (dry-run ≠ LB) |
| **Local test sets** | **val18**: 18 held-out val tasks (12 FastAPI, 6 Rich), one correct-fix control per task, scored on the 17 whose control passes. **val32**: all 32 val tasks. Both use the official harness `Evaluator`, the same budget and GPU as Kaggle, and run tasks one at a time |
| **Run-to-run noise** | The public LB has about 58 tasks (≈0.017 per task). Identical v10 files scored 0.17, 0.13 and 0.18; identical v9 files 0.17 and 0.15 |
| **Tracking** | `logs/experiments/experiment_log.csv`, `performance_over_time.md`, `strategy_comparison.md` |

Team leaderboard high so far: **0.18** (`phase2_ameya_budgetfit_v3`, ref 58757014). The Phase 1 baseline remains **0.12**. Kaggle leaderboard scores, Naga four-task smoke rates, and Naga's local 17-task aggregate are different evaluations and are not compared as percentages.

## 3.2 Results (verified through Nov 25)

| Date | Architecture | Folder submitted | Kaggle score | Public LB |
| --- | --- | --- | --- | --- |
| Oct 27 | Baseline | `phase1_baseline/` | **0.12** | first score |
| Oct 28 | Structured CoT | `phase2_prompting_v1/` | **0.06** | did not replace 0.12 |
| Oct 29–30 | Fast loop | `phase2_fast_v1/` | **0.12** | tied (ref 57789284) |
| Oct 30 | Fast loop | `phase2_fast_v2/` | **0.08** | did not replace 0.12 (ref 57823607) |
| Oct 31 | Fast loop | `phase2_fast_v3/` | **0.13** | new best (ref 57859685; scored Nov 2) |
| Nov 2 | Fast loop | `phase2_fast_v4/` | **0.13** | tied v3 (scored Nov 3) |
| Nov 4 | Names-first (Ritika arch 1) | `phase2_ritika_names_first_v1/` | **0.12** | ref 57992173 |
| Nov 5–6 | Graph retrieval | `phase2_retrieval_v2/` | **0.12** | ref 58038995 |
| Nov 6 | Multi-agent | `phase2_multagent_v1/` | **0.08** | below fast 0.13 |
| Nov 8 | LoRA | `phase2_lora_v1/` | — (timeout) | ref 58114338 (7m/40) |
| Nov 8–9 | LoRA | `phase2_lora_v1/` | **0.10** | ref 58147267 (5m/30) |
| Nov 10 | Sequential pipeline (Ritika arch 2) | `phase2_ritika_pipeline_v1/` | **0.13** | ref 58212197; tied fast best |
| Nov 11 | Parallel ensemble (Ritika arch 3) | `phase2_ritika_ensemble_v1/` | **0.10** | ref 58246143 |
| Nov 12 | Pipeline, 4.5 min / 26 calls | `phase2_ritika_pipeline_budget45/` | **0.13** | ref 58261221; no change vs 6 min |
| Nov 13 | Pipeline, reproduce-first fixer | `phase2_ritika_pipeline_v2/` | **0.01** | ref 58288232; shared scratch file (failed approach) |
| Nov 13–14 | Budget-Fit | `phase2_budgetfit_v1/` | **0.13** | tied fast_v3/v4 |
| Nov 14–15 | Budget-Fit v2 | `phase2_budgetfit_v2/` | **0.12** | below v1 |
| Nov 16 | Budget-Fit v9 | `phase2_budgetfit_v9/` | **0.17** | prior team best; ref 58405808 |
| Nov 17 | Budget-Fit v10 | `phase2_budgetfit_v10/` | **0.17** | ref 58449389; identical rerun later scored 0.13 |
| Nov 18 | Budget-Fit v11 | `phase2_budgetfit_v11/` | **0.15** | ref 58495968 |
| Nov 18 | Ameya Budget-Fit v1 | `phase2_ameya_budgetfit_v1/` | **0.17** | ref 58487702 |
| Nov 19 | Ameya Budget-Fit v2 | `phase2_ameya_budgetfit_v2/` | **0.15** | ref 58536963; no lift |
| Nov 19 | Budget-Fit v10 rerun | `phase2_budgetfit_v10/` | **0.13** | ref 58534768; identical files to the 0.17 run |
| Nov 20 | Budget-Fit v12 | `phase2_budgetfit_v12/` | **0.15** | ref 58597328 |
| Nov 23 | Ameya Budget-Fit v3 | `phase2_ameya_budgetfit_v3/` | **0.18** | current team high; ref 58757014 (team B); files identical to v10 |
| Nov 23 | Budget-Fit v9 rerun | `phase2_budgetfit_v9/` | **0.15** | ref 58751212; identical files to the 0.17 run |

### Result visualization (score deltas vs baseline)

| Architecture | vs baseline 0.12 |
|---|---|
| Prompting v1 | **−0.06** |
| Fast v1 | **0** |
| Fast v2 | **−0.04** |
| Fast v3 | **+0.01** |
| Fast v4 | **+0.01** (tied v3) |
| Retrieval v2 | **0** (tied baseline; −0.01 vs fast) |
| Multi-agent | **−0.04** |
| LoRA | **−0.02** |
| Budget-Fit v1 | **+0.01** |
| Budget-Fit v2 | **0** |
| Budget-Fit v9 | **+0.05** (prior team best) |
| Budget-Fit v10 | **+0.05** (rerun +0.01) |
| Names-first (Ritika arch 1) | **0** |
| Sequential pipeline (Ritika arch 2) | **+0.01** |
| Parallel ensemble (Ritika arch 3) | **−0.02** |
| Pipeline v2 (reproduce-first) | **−0.11** |
| Ameya Budget-Fit v3 | **+0.06** (current team high) |

The existing screenshots cover submissions through Nov 22: [`kaggle_submissions/evidence/kaggle_submissions_all_nov4.webp`](../kaggle_submissions/evidence/kaggle_submissions_all_nov4.webp) and [`kaggle_submissions/evidence/kaggle_submissions_nov22.png`](../kaggle_submissions/evidence/kaggle_submissions_nov22.png). The evidence checklist records later verified scores and identifies the Ameya screenshot and final-submission evidence as still pending: [`EVIDENCE_TODO.md`](../kaggle_submissions/evidence/EVIDENCE_TODO.md).

### Naga paired smoke runs (not leaderboard scores)

All four runs used four gold-valid `smoke5` tasks; `fastapi_14186` was excluded after its gold control failed required-test verification. Generation is stochastic, and fast_v3 itself varied from 2/4 to 3/4.

| Candidate record | Run ID | Candidate | fast_v3 | Runtime evidence | Evidence SHA-256 |
|---|---|---:|---:|---|---|
| Architecture 1 historical notebook-only | `20261123T092803Z` | **3/4** | 2/4 | candidate mean 140.5 s/task; full notebook runtime not preserved | notebook `9e85c19598d31ffaf88cb135f491131d4e8b9bf3d774cfc8b553155a92d901ff` |
| Architecture 2 v1 | `20261123T111228Z` | **1/4** | 3/4 | log 2362.01 s; candidate mean 226.67 s/task | ZIP `f5bb0edf590003ebaa7064ca2169b18f3c13a041aa9983cd8a2d44267b4db40e` |
| Architecture 2 v2 | `20261123T185407Z` | **3/4** | 2/4 | Kaggle 2195.2 s; candidate mean 180.95 s/task | ZIP `8ae8f0526276cbc655c685c975a4213107988127f2c8a17de046e8841aaa5e27` |
| Architecture 1 separate evidence completion | `20261123T194616Z` | **2/4** | 3/4 | log 2222.04 s; candidate mean 216.50 s/task | ZIP `bdfeced3222667d9afdd26bc94a71dd45bbad2cb5610cb9bce0ebe0efb47126e` |

### Naga Architecture 2 deterministic `val18` aggregate (not a leaderboard score)

| Tasks | Sessions | Batches | Infrastructure errors | fast_v3 | Revert-and-Retry v2 | Paired outcomes (both/ref/candidate/neither) | Exact p | Genuine retries |
|---:|---:|---:|---:|---:|---:|---|---:|---:|
| 17 | 34 | 6/6 | 0 | **9/17 (52.9%)** | **5/17 (29.4%)** | 5 / 4 / 0 / 8 | **0.125** | **0** |

The aggregator enforced the declared global task order, one session per task-arm, six unique batch IDs, exact architecture/evaluator/control/evaluation-limit agreement, dependency integrity, and absence of missing or corrupted evidence. Only batch-local `testdeps_site` and `wheels_merged` locations were excluded from cross-batch comparison; their substantive contents and per-archive integrity remained checked.

## 3.3 Result analysis

1. **Pacing matters, but a larger budget alone is not sufficient.** Fast v3 gained +0.01 over baseline; Budget-Fit v9's batching rule reached +0.05 and Ameya v3 reached the current team-high +0.06, while other 8-minute variants did not improve consistently.
2. **Heavy planning prompts hurt.** ReAct-style plan–act–verify scored **0.06**.
3. **Over-tight tool caps hurt.** Cutting to 15 tool calls scored **0.08**.
4. **Retrieval did not lift LB.** Graph tools + cookbooks scored **0.12** vs fast **0.13**.
5. **LoRA did not lift LB.** Traj short adapter scored **0.10**; 7m budget timed out.
6. **Dry-run ≠ leaderboard.** Notebook chase/inject fixes do not ship in the zip.
7. **Error taxonomy (Phase 3).** See *Error analysis* below and [`logs/experiments/error_analysis.md`](../logs/experiments/error_analysis.md).
8. **Naga's larger Architecture 2 result is negative.** Architecture 1's two separate smoke runs changed from 3/4 to 2/4 while fast_v3 also changed. In the completed 17-task evaluation, Architecture 2 v2 resolved four fewer tasks than fast_v3 and produced no candidate-only wins. Its retry benefit remains unobserved because no retry-eligible sequence activated the full branch.

### Error analysis of the best agent (v10, 32 val tasks × 4 runs) — Ritika

v10 passed 16/32 val tasks. Each failure was classified by comparing the files the agent edited with the files in the reference fix:

| Outcome | Tasks |
|---|---|
| Passed | 16 |
| **Missed files** (edited some of the right files, not all) | **6** |
| **Right file, wrong fix** | **6** |
| Wrong file | 3 |
| Empty patch | 1 |

| | Passed tasks | Failed tasks |
|---|---|---|
| Mean files in the reference fix | 1.1 | 2.6 |
| Mean changed lines in the reference fix | 5.9 | 58.6 |

Across four runs on the same 32 tasks (v10, v10 with 32 calls, v10 at temperature 0, v12), **12 tasks passed every time, 15 never, and 5 only sometimes**. Every score difference between these configurations, and between identical LB reruns, comes from those five. Findings:
1. The agent reliably solves small single-file fixes and almost nothing larger. Finding the file is mostly solved (3/32 wrong file); the failures are incomplete multi-file edits and wrong fixes.
2. Budget and sampling knobs (32 calls, temperature 0) stayed inside run-to-run variation.
3. Nine pipeline and names-first configurations on val18 all landed at 6–8/17, passing the same tasks: a plateau that prompts and structure did not move.

### Final agent selection (merge decision) — Ritika

`agent/merged/` is **byte-identical to `phase2_budgetfit_v10`**: a single `LlmAgent` with the Budget-Fit budget (8 min / 28 calls / 80 turns / 240 s commands, thinking 4096) and the v10 prompt. Every candidate was compared on LB and local evidence ([`merge_decision.md`](../logs/experiments/merge_decision.md)). The only score above 0.17 (Ameya v3, 0.18) used v10's files unchanged; every architecture that changed v10's behaviour (extra localization rules, broken-call recovery, call-site sweep, verify loop, critic, self-check, revert-and-retry) scored the same or lower. Its pieces came from the public Budget-Fit agent (Apache 2.0, brought in by Sneha), Sneha's edit-recovery rules, and Ritika's batching rule and prompt rewrite.

### Challenges (so far)

| Challenge | Mitigation |
|---|---|
| ~12 h wall-clock across many tasks | Cap ~5 min/task; avoid 8-minute eval |
| Truncated tool stdout | Prefer short pytest / `tail`; small `read_file` windows |
| Localization under limited context | Fast loop first; graph/analyzer only after LB rises |
| Large data footprint (~20–21 GB full) | Selective ~880 MB; skip `snapshots/` |
| 1 submit / day | One controlled change per upload |
| LoRA compute vs course timeline | Tried; **0.10** no lift — do not burn more days on same adapter |

### Lessons learned (preliminary)

1. A valid **minimal baseline** and fixed **local split** are prerequisites for fair comparisons.  
2. **Prompts and budgets** come before LoRA; an oversized per-task budget is an easy failure mode.  
3. Retrieval here means **graph/embedding tools**, not Wikipedia-style RAG.  
4. Multi-agent (analyzer + coder) is a Phase 2 track, not a Phase 1 requirement.  
5. Course credit needs **Kaggle uploads + documented scores**, not only local folders.
6. **One leaderboard run cannot rank agents** whose difference is under about ±3 tasks: identical files moved between 0.13 and 0.18. Repeated draws and paired local tests are needed.
7. **Simple beat structured.** Single-agent Budget-Fit beat the sequential pipeline, the parallel ensemble and the analyzer + coder design; extra stages cost time and thinking per stage.
8. **Anything that delays the first edit becomes an empty patch**, whatever its intent (more thinking, more search, check-first steps).
9. **Test the way the scorer runs.** A design that wrote a shared scratch file passed locally and scored 0.01 on Kaggle.

## 3.4 Status, future work, and contributions

### Status through Phase 2

| Phase | Local work | Status | Pending |
|---|---|---|---|
| 0 Proposal | Abstract + PDF archived | Done | — |
| 1 Setup + baseline | Notes, data, split, `phase1_baseline/` | Scored **0.12** | — |
| 2 Experiments | Official LB through `budgetfit_v9`, four separate Naga smoke records, and final six-batch Architecture 2 `val18` aggregate | Phase 2 best **0.17**; Naga evidence preserved; Architecture 2 local evaluation complete | — |
| 3–5 | Ameya v3 reached the current team high **0.18**; final selection + report/presentation | In progress | Final LB submission, ranking evidence, complete report, slides and peer review |

### Future work

| Direction | Why it matters | Status |
|---|---|---|
| Select the final team agent using existing leaderboard and local evidence | Ameya v3 is the current official team high at 0.18; Architecture 2 showed no local lift | Team decision pending |
| Analyze why no Architecture 2 task reached a genuine retry | Clarifies prompt adherence and trigger design without changing the completed result | Optional future research, not required for finalization |
| Error analysis on failed tasks | Localization vs bad edit vs test fail | Architecture 2 synthesis complete; broader team synthesis pending |
| LoRA v2 on our own passing runs | The remaining failures are wrong fixes, which prompts did not move; v1 (0.10) trained on another agent's runs, the first 512 tokens only, with loss on every token | Prepared (PR #17): 50 passing trajectories / 946 steps, per-step samples, chat template, assistant-only loss; A/B on 16 unseen tasks. Not trained (GPU quota) |
| Stronger verify-before-submit policy | Reduce patches that fail hidden tests | Phase 3–4 |

### Remaining report placeholders and dependencies

| Placeholder | Dependency before it can be finalized |
|---|---|
| Final leaderboard score and ranking | Explicitly approved final submission and captured Kaggle result |
| What we would try next with more compute/time | Broader leaderboard error analysis and an explicitly triggerable retry study |
| What we would not repeat | Final synthesis of failed approaches and run costs |
| Open questions after the final leaderboard score | Final score and task-level evidence |
| Contribution table rows other than Naga | Verification from the respective team members/records |
| Presentation/slides and peer-review completion | Phase 5 team work |
| Reference [14] source attachment | The cited course handout PDF is not present under `reference_docs/`; restore it or replace the citation with a stable course URL before final export |

### Contribution table

| Member | Responsibilities | Work completed |
|---|---|---|
| Ameya Satish Khond | | |
| Centhurvelan Ramalingam Sakthivel | | |
| Naga Sai Haritha Gottumukkala | Self-check and bounded revert-and-retry architectures; fair-evaluation evidence and recovery audit | Implemented Architecture 1 and Architecture 2 v1/v2; preserved four distinct smoke records; recovered the historical Architecture 1 notebook record; completed the separate Architecture 1 evidence run; executed and verified six deterministic Architecture 2 batches; implemented the strict offline aggregator and regression tests; documented the negative result and zero genuine retry activations |
| Prathmesh Mankar | | |
| Rajesh Paruchuri | | |
| Ritika Mukesh Neema | Three architectures (names-first single agent, sequential pipeline, parallel ensemble); Budget-Fit v9–v13; local evaluation sets; error analysis; merge decision; LoRA v2 preparation; Kaggle team A leader | 11 LB submissions incl. **0.17** (v9, v10, team A best); v10 is the merged agent and the files behind team B's 0.18; val18 and val32 test sets with per-task controls; error analysis (32 tasks × 4 runs); found the shared-scratch-file failure (0.01); shared dry-run notebook fixes (input-path fallback, `summary.json`, `src/` layout, adapter loading); evidence, status and score tracking |
| Sneha Singh | | |
| Tejas Nandkishor Sawant | | |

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

[14] DATA 266, “Group Project: Active Kaggle Competition,” Fall 2026 course handout. The source PDF is not currently archived in this repository.

[15] Group 4 internal notes: [`reference_docs/phase2_research_brief.md`](../reference_docs/phase2_research_brief.md), [`logs/experiments/failed_approach.md`](../logs/experiments/failed_approach.md).

---

*Report structured for the Canvas Group Project Report requirements. Naga's planned architecture implementation and evaluation work is complete; remaining team-level dependencies are listed in §3.4.*
