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

We enter the Gemma 4 Developer Agent competition on Kaggle, where an autonomous agent must navigate a frozen Python repository, reason about a GitHub-style issue, and produce a patch that passes hidden validation tests. Using the required Gemma 4 quantized instruction model and Google’s Agent Development Kit (ADK), we build a reproducible agent pipeline and improve it through controlled experiments. Phase 1 establishes a minimal single-agent baseline (simple prompt + core harness tools) and a fixed local validation split (97 train / 32 val). Official leaderboard scores range from **0.06** to the current team high **0.18** for `phase2_ameya_budgetfit_v3`, compared with the **0.12** baseline. Ameya's static-analysis gate variant (`phase2_ameya_staticgate_v4`) scored **0.15** (ref 58963575), below v3. Naga's local Revert-and-Retry evaluation was negative (5/17 versus `fast_v3` 9/17) and produced no genuine retry activation. Dry-run, local, and official leaderboard evidence are kept distinct. Final team selection, leaderboard submission, report completion, and presentation remain pending.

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
| Ameya Budget-Fit v1/v2/v3 | Budget-Fit variants | `phase2_ameya_budgetfit_v1/` → `v3/` | Independent v1; v2 cookbooks/no `write_file`; v3 restored the short v10 recipe | **0.17 / 0.15 / 0.18**; v3 is current team high (ref 58757014) |
| Ameya static-analysis gate (v4) | Static gate | `phase2_ameya_staticgate_v4/` | `py_compile`/import check after every edit before submit | **0.15** (ref 58963575); below v3 |
| Ameya surgical minimal-diff (v5) | Surgical | `phase2_ameya_surgical_v5/` | Tiny `edit_file` patches; diff-size check | Not submitted yet |
| Naga Self-Check | Final diff self-check | `phase2_naga_selfcheck_v1/` | Bounded status/diff review before submit | two paired smoke runs; LB **0.13** (ref 58966243; merged PR #27) |
| Naga Revert-and-Retry | Bounded retry | `phase2_naga_revert_retry_v1/`, `phase2_naga_revert_retry_v2/` | Snapshot/test/conditional one-retry workflow; v2 phase ordering and recovery | final local `val18`: v2 5/17 vs fast_v3 9/17; p=0.125; 0 infrastructure errors and 0 genuine retries |
| Budget 8m | Budgets | `experiments/budgets/eval_8m_32.yaml` | Too long per task | Not submitted; failed approach |

**Justification summary.** We change **one knob per submit**. Heavy ReAct-style prompting and a 15-call cap hurt. Graph retrieval, multagent (**0.08**), and LoRA (**0.10**) did not beat the fast loop on the public LB. Budget-Fit v9's batching rule reached **0.17**; Ameya v3 later produced the current team-high official score, **0.18**. Naga's controlled local results do not establish a leaderboard winner; the completed Architecture 2 aggregate was a negative result against fast_v3.

### Strategy details

**Prompting v1.** Plan before every call, reproduce the bug, avoid `tests/`. Scored **0.06** (negative result).

**Fast v1–v4.** Six tools; short localize → edit → verify → submit loop. v1 tied baseline (**0.12**). v2’s 15-call cap scored **0.08**. v3’s 6-minute session scored **0.13**. v4 dropped `write_file` and tied **0.13**.


**Retrieval v2.** Code-graph lookup + cookbooks (not document RAG). LB **0.12**; no lift vs fast **0.13**.

**Multi-agent v1.** Architecture owner: Rajesh Paruchuri. LB zip (Nov 6, Sneha upload): single coder, no analyzer, fast_v4 alias/may_v1 checklists. Scored **0.08**.

**LoRA v1.** Traj short PEFT on competition QAT 31B (`main_lora`, r=16). First LB zip timed out at 7m/40; retry at 5m/30 scored **0.10**. Dry-run GATE_PASS needed notebook gold inject (does not ship). Do not resubmit.

**Naga architectures.** Self-Check adds a bounded final diff review; its two small smoke runs varied and do not establish a gain. Revert-and-Retry snapshots one file before editing and conditionally restores it for one revised attempt. Its final local `val18` result was negative: v2 scored 5/17 versus `fast_v3` 9/17 (p=0.125), with no genuine retry activation. Detailed run IDs and hashes are maintained in `EVIDENCE_TODO.md`. Self-Check leaderboard ref 58966243 scored **0.13**, as recorded by merged PR #27; this official score remains separate from the local evaluations.

**Failed approach (required).** 8-minute per-task budget (`eval_8m_32.yaml`) risks exhausting the ~12 h window; LoRA **7m** confirmed **Notebook Timeout**. Prefer ~5 min / ≤30 calls (LoRA ≤**5.0**). Full write-up: [`logs/experiments/failed_approach.md`](../logs/experiments/failed_approach.md).

**Ameya Phase 3 packages.** Ameya's Budget-Fit folders on main are `phase2_ameya_budgetfit_v1` (0.17), `v2` (0.15), and `v3` (0.18, the same files as Ritika's v10). Two further packages were added on this branch, each submitted or prepared separately (1 Kaggle submit per day). *Static-analysis gate (`phase2_ameya_staticgate_v4`)* adds a `py_compile`/import check after every edit; it scored **0.15** (ref 58963575), so the extra gate did not help. *Surgical minimal-diff (`phase2_ameya_surgical_v5`)* restricts edits to tiny patches with a diff-size check; it is prepared but not yet submitted.

---

# 3. Evaluation, Result Analysis, and Visualization

## 3.1 Evaluation protocol

| Item | Detail |
|---|---|
| **Official metric** | % of issues resolved (PASS/FAIL after patch apply + hidden pytest) |
| **Official scoring** | Kaggle scores the uploaded agent **zip** |
| **Local check** | Fixed 97/32 split + 5-task dry-run notebooks (dry-run ≠ LB) |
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
| Nov 5–6 | Graph retrieval | `phase2_retrieval_v2/` | **0.12** | ref 58038995 |
| Nov 6 | Multi-agent | `phase2_multagent_v1/` | **0.08** | below fast 0.13 |
| Nov 8 | LoRA | `phase2_lora_v1/` | — (timeout) | ref 58114338 (7m/40) |
| Nov 8–9 | LoRA | `phase2_lora_v1/` | **0.10** | ref 58147267 (5m/30) |
| Nov 13–14 | Budget-Fit | `phase2_budgetfit_v1/` | **0.13** | tied fast_v3/v4 |
| Nov 14–15 | Budget-Fit v2 | `phase2_budgetfit_v2/` | **0.12** | below v1 |
| Nov 16 | Budget-Fit v9 | `phase2_budgetfit_v9/` | **0.17** | prior team best; ref 58405808 |
| Nov 17 | Budget-Fit v10 | `phase2_budgetfit_v10/` | **0.17** | ref 58449389; identical rerun later scored 0.13 |
| Nov 18 | Budget-Fit v11 | `phase2_budgetfit_v11/` | **0.15** | ref 58495968 |
| Nov 18 | Ameya Budget-Fit v1 | `phase2_ameya_budgetfit_v1/` | **0.17** | ref 58487702 |
| Nov 19 | Ameya Budget-Fit v2 | `phase2_ameya_budgetfit_v2/` | **0.15** | ref 58536963; no lift |
| Nov 20 | Budget-Fit v12 | `phase2_budgetfit_v12/` | **0.15** | ref 58597328 |
| Nov 23 | Ameya Budget-Fit v3 | `phase2_ameya_budgetfit_v3/` | **0.18** | current team high; ref 58757014 |
| Nov 26 | Ameya static-analysis gate (v4) | `phase2_ameya_staticgate_v4/` | **0.15** | ref 58963575; below v3 |
| Nov 26 | Naga Self-Check | `phase2_naga_selfcheck_v1/` | **0.13** | ref 58966243; score recorded by merged PR #27 |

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
| Ameya Budget-Fit v3 | **+0.06** (current team high) |
| Ameya static-analysis gate (v4) | **+0.03** |

The existing screenshots cover submissions through Nov 22: [`kaggle_submissions/evidence/kaggle_submissions_all_nov4.webp`](../kaggle_submissions/evidence/kaggle_submissions_all_nov4.webp) and [`kaggle_submissions/evidence/kaggle_submissions_nov22.png`](../kaggle_submissions/evidence/kaggle_submissions_nov22.png). Later verified submissions and remaining screenshot evidence are tracked in [`EVIDENCE_TODO.md`](../kaggle_submissions/evidence/EVIDENCE_TODO.md).

Naga's local smoke and aggregate evidence is recorded in [`EVIDENCE_TODO.md`](../kaggle_submissions/evidence/EVIDENCE_TODO.md), separate from leaderboard results.

## 3.3 Result analysis

1. **Pacing matters, but a larger budget alone is not sufficient.** Fast v3 gained +0.01 over baseline; Budget-Fit v9's batching rule reached +0.05 and Ameya v3 reached the current team-high +0.06, while other 8-minute variants did not improve consistently.
2. **Heavy planning prompts hurt.** ReAct-style plan–act–verify scored **0.06**.
3. **Over-tight tool caps hurt.** Cutting to 15 tool calls scored **0.08**.
4. **Retrieval did not lift LB.** Graph tools + cookbooks scored **0.12** vs fast **0.13**.
5. **LoRA did not lift LB.** Traj short adapter scored **0.10**; 7m budget timed out.
6. **Dry-run ≠ leaderboard.** Notebook chase/inject fixes do not ship in the zip.
7. **Error taxonomy (Phase 3).** Template ready in [`logs/experiments/error_analysis.md`](../logs/experiments/error_analysis.md); populate with failed-task traces during merge.
8. **Naga's Architecture 2 result is negative.** Revert-and-Retry v2 resolved 5/17 versus `fast_v3` 9/17, and the defining retry branch never activated.
9. **Static compile/import gate lowered the score (Phase 3).** Ameya's static gate (v4) scored **0.15** versus **0.18** for v3 (same budget). A likely reason is that the extra verification calls use budget without improving the patch; this is a hypothesis we have not tested on traces.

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

## 3.4 Status, future work, and contributions

### Status through Phase 2 and early Phase 3

| Phase | Local work | Status | Pending |
|---|---|---|---|
| 0 Proposal | Abstract + PDF archived | Done | — |
| 1 Setup + baseline | Notes, data, split, `phase1_baseline/` | Scored **0.12** | — |
| 2 Experiments | Official LB through `budgetfit_v9`, four separate Naga smoke records, and final six-batch Architecture 2 `val18` aggregate | Phase 2 best **0.17**; Naga evidence preserved; Architecture 2 local evaluation complete | — |
| 3 Ameya packages | v4 static gate scored **0.15**; surgical v5 prepared, not submitted | In progress | Submit v5 when a slot is free |
| 3–5 | Ameya v3 reached the current team high **0.18**; final selection + report/presentation | In progress | Final LB submission, ranking evidence, complete report, slides and peer review |

### Future work

| Direction | Why it matters | Status |
|---|---|---|
| Select the final team agent using existing leaderboard and local evidence | Ameya v3 is the current official team high at 0.18; Architecture 2 showed no local lift | Team decision pending |
| Error analysis on failed tasks | Localization vs bad edit vs test fail | Broader team synthesis pending |
| Stronger / longer LoRA (only if new trajectories + local A/B > 0.13) | Prior short LoRA scored **0.10** | Low priority |
| Stronger verify-before-submit policy | Reduce patches that fail hidden tests | Phase 3–4 |

### Remaining report placeholders and dependencies

| Placeholder | Dependency before it can be finalized |
|---|---|
| Final selected agent and rationale | Team decision using the current Ameya v3 0.18 and prior experiment evidence |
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
| Ameya Satish Khond | Kaggle packaging and validation; Phase 3 architecture design (Budget-Fit, static-analysis gate, surgical minimal-diff); experiment logging and evidence documentation; Git branch and PR | Built reproducible `submission.zip` packages (`agent.yaml` at archive root) and `scripts/validate_submission_package.py`; wrote build and validate notebooks; submitted Budget-Fit v3 **0.18** (ref 58757014) and static-analysis gate (`phase2_ameya_staticgate_v4`) **0.15** (ref 58963575); prepared surgical (`phase2_ameya_surgical_v5`, not yet submitted); logged all scores in `GROUP_STATUS.md`, `experiment_log.csv`, evidence and architecture docs; opened [PR #18](https://github.com/RitikaMNeema/data266-gemma4-agent/pull/18) from `ameya-phase3-architectures` |
| Centhurvelan Ramalingam Sakthivel | | |
| Naga Sai Haritha Gottumukkala | Self-check and bounded revert-and-retry architectures | Implemented both architectures, paired evaluation tools, strict batch aggregation, and evidence for the negative local result |
| Prathmesh Mankar | | |
| Rajesh Paruchuri | | |
| Ritika Mukesh Neema | | |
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
