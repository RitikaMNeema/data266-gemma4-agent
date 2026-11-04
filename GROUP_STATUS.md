# Group 4 — Master Plan & Status

**Repo:** https://github.com/RitikaMNeema/data266-gemma4-agent  
**Course:** DATA 266 Fall 2026 · 35 marks (G.1–G.6)  
**Competition:** [Gemma 4 Developer Agent](https://www.kaggle.com/competitions/gemma-4-developer-agent)  
**Final Kaggle deadline:** Dec 2, 2026 · **Course baseline target:** Nov 1, 2026  
**Last updated:** 2026-11-04  

> **How to use:** This is the **one** file for live project status. Check `[x]` when done. Experiment history → `logs/experiments/experiment_log.csv`. Roles rotate — slots below are ownership hints, not permanent assignments.

> **IMPORTANT — team download Kaggle dataset:** Full set is **~20–21 GB** (includes `snapshots/`). Team standard: **selective ~880 MB** → `data/raw/` (skip `snapshots/`). See [README §2.4](README.md#24-competition-data--required-team).

---

## Scoreboard (course rubric)

| ID | Component | Marks | Status | What's pending |
|---|---|---|---|---|
| G.1 | Competition understanding + setup | 5 | 🟡 Almost done | Re-check live Kaggle Overview/Rules before first submit |
| G.2 | Data/env + baseline modeling | 5 | 🟢 Baseline scored | Combined submissions screenshot in evidence ✅ |
| G.3 | Model/agent improvement + experiments | 5 | 🟡 v3/v4 tied 0.13 | Need a lift above 0.13. retrieval_v2 / fast_v5 dry-run 4/5 (14371 still fails). |
| G.4 | Kaggle submission + performance tracking | 5 | 🟡 Scores logged | LB best **0.13** (v3=v4); evidence checklist updated. Next zip only if dry-run clearly better. |
| G.5 | Final analysis + presentation | 5 | ⚪ Not started | Fill `reports/report.md` + slides (Phase 4–5) |
| G.6 | Class ranking + improvement vs baseline | 10 | ⚪ Not started | Needs baseline + best Kaggle scores |
| | **Total** | **35** | | |

Legend: 🟢 Done · 🟡 Partial · ⚪ Not started

---

## Kaggle — submit then update this file

Local work alone does **not** finish G.2 / G.4. After every Kaggle upload, update **this file** + README score log.

| Step | Action | Link / path |
|---|---|---|
| 1 | Accept rules | https://www.kaggle.com/competitions/gemma-4-developer-agent/rules |
| 2 | Zip a phase folder | `kaggle_submissions/phase1_baseline/` or `phase2_*/` |
| 3 | Upload (1 / day) | Competition → Submit · or CLI in [README §0.1](README.md#01-kaggle--team-submit--update-status) |
| 4 | Wait for score | Competition → Submissions |
| 5 | Update **GROUP_STATUS** | Tick 1.5 / 2.7 / checkboxes below; fill “What’s pending” |
| 6 | Update README score log | [README §0.1 score table](README.md#01-kaggle--team-submit--update-status) |
| 7 | Log CSV + screenshot | `logs/experiments/experiment_log.csv` · `kaggle_submissions/evidence/` |

| Submit by | Folder | Done? | Score | Built by | Submitted by / date | GROUP_STATUS updated? |
|---|---|---|---|---|---|---|
| **Nov 1** | `phase1_baseline/` | ☑ | 0.12 | Sneha | Ritika / Oct 27 | ☑ |
| **Oct 28** | `phase2_prompting_v1/` | ☑ do not resubmit | 0.06 | Sneha | Ritika / Oct 28 | ☑ |
| **Oct 29–30** | `phase2_fast_v1/` | ☑ do not resubmit | 0.12 | Sneha | Sneha / Oct 29–30 | ☑ |
| **Oct 30** | `phase2_fast_v2/` | ☑ do not resubmit | 0.08 | Sneha | Sneha / Oct 30 | ☑ |
| **Oct 31** | `phase2_fast_v3/` | ☑ submitted | **0.13** | Sneha | Sneha / Oct 31 — ref 57859685; do not resubmit | ☑ |
| **Nov 2** | `phase2_fast_v4/` | ☑ submitted | **0.13** | Sneha | Sneha / Nov 2 — tied v3; do not resubmit | ☑ |
| **pending** | `phase2_fast_v5/` | ☐ after GPU dry-run 5/5 | — | Sneha + Ritika | dry-run 4/5; 14371 needs PASS; Sneha built, Ritika running + may modify | ☐ |
| **pending** | `phase2_retrieval_v2/` | ☐ after local dry-run 5/5 | — | Sneha | dry-run 4/5; 14371 params-only; prompt hardened | ☐ |
| **hold** | `phase2_multagent_v1/` | ☐ after score > 0.13 | — | Sneha | — | ☐ |

---

## Phase status (tasks + pending)

| Phase | Window | Local work | Status | What's pending |
|---|---|---|---|---|
| **0** Proposal | submitted | Abstract + PDFs archived | 🟢 Done | — |
| **1** Setup + baseline | Oct 26 – Nov 1 | Notes, data, split, baseline agent + zip | 🟢 Scored 0.12 | Evidence screenshot ✅ |
| **2** Experiments | Nov 2 – Nov 15 | Prompting 0.06; fast 0.12/0.08; v3=v4=**0.13** | 🟡 Need lift above 0.13 | Fix 14371 / new strategy before next submit |
| **3** Merge + analysis | Nov 16 – Nov 25 | Candidate zip staged | ⚪ Not started | Pick best scorer; error analysis; team merger |
| **4** Final package | Nov 26 – Dec 2 | Report outline only | ⚪ Not started | Final submit; fill report |
| **5** Present + peer review | Early Dec | — | ⚪ Not started | Slides + peer forms |

### Phase 1 — tasks

| Task | Subtasks | Status | What's pending |
|---|---|---|---|
| 1.1 Competition understanding | Notes, constraints, metric, zip format | 🟢 Done | Optional: re-read live Kaggle pages |
| 1.2 Environment + data | Auth, selective download (~880MB), explore 129 tasks | 🟢 Done | — |
| 1.3 Local split | `local_split.json` 97/32 seed 42 | 🟢 Done | — |
| 1.4 Baseline agent | `agent/baseline/` + package `kaggle_submissions/phase1_baseline/` | 🟢 Done | — |
| 1.5 **Kaggle baseline** | Accept rules → upload `phase1_baseline/` → score 0.12 logged | 🟢 Scored | Screenshot still missing |

### Phase 2 — tasks

| Task | Subtasks | Status | What's pending |
|---|---|---|---|
| 2.1 Prompting | Plan–act–verify prompt + `phase2_prompting_v1/` | 🟢 Scored 0.06 | Do not resubmit |
| 2.1b Fast agent | `phase2_fast_v1/` short loop, thinking 512 | 🟢 Scored **0.12** | Tied baseline; do not resubmit |
| 2.1c Fast v2 | `phase2_fast_v2/` tool calls 30→15 | 🟢 Scored **0.08** | ref 57823607. Do not resubmit. |
| 2.1d Fast v3 | `phase2_fast_v3/` session 5→6 min | 🟢 Scored **0.13** | ref 57859685; new LB best; do not resubmit |
| 2.1e Fast v4 | `phase2_fast_v4/` no write_file; alias/may_v1 prompt; dry-run env fixed | 🟢 Scored **0.13** | Tied v3; same 6m/30; do not resubmit |
| 2.2 Budgets | ~5 min / ~24–28 calls; ineffective 8m documented | 🟢 Done | — |
| 2.3 Retrieval | Cookbook gates in `phase2_retrieval_v2/` | 🟡 Dry-run 4/5 | Hold until 14371 PASS / score > 0.13 |
| 2.4 Multi-agent | Analyzer once, no shell, in `phase2_multagent_v1/` | 🟢 Rewritten Oct 29 | Hold |
| 2.5 LoRA | Scaffold only (no weights) — **optional by design** | 🟢 Scaffold done | Train only after score rises |
| 2.6 Docs / logs | Failed approach, strategy comparison, notebook Phase 2 sections | 🟢 Done | — |
| 2.7 **Kaggle Phase 2 submits** | Prompting 0.06; fast 0.12/0.08; v3=v4=0.13 | 🟡 Need >0.13 | Hold upload until dry-run beats prior + new lever |

Details / checkboxes below · Plan: [`PROJECT_PLAN.md`](PROJECT_PLAN.md)

---

## Repo structure rule (no phase folders)

Phases live **only** in this status file (timeline). Do **not** create `phase1/` / `phase2/` folders for notebooks or competition artifacts.

| Area | Organize by | Example |
|---|---|---|
| Notebooks | topic / number | `notebooks/group4_gemma4_agent.ipynb` |
| Reference docs | notes / PDFs / diagram | `reference_docs/` |
| Data | raw / splits | `data/raw/`, `data/splits/` |
| Agent | version role | `agent/baseline/` |
| Phase 2 agents | submit folders | `kaggle_submissions/phase2_*/` |
| Extras | budgets / LoRA | `experiments/budgets/`, `experiments/lora/` |
| Kaggle submissions | phase folders + evidence | `kaggle_submissions/phase*/`, `kaggle_submissions/evidence/` |

---

# PHASE 0 — Proposal ✅

- [x] Choose competition (Gemma 4 Developer Agent)
- [x] Write one-page proposal (title, problem, approach, challenges, metrics, roles, milestones)
- [x] Submit proposal to course
- [x] Archive PDF → `reference_docs/proposal/DATA266_Project_Proposal.pdf`
- [x] Archive assignment → `reference_docs/DATA_266_Group_Project_Fall_2026.pdf`

---

# PHASE 1 — Setup + baseline (G.1 + G.2) · Oct 26 – Nov 1 · LOCAL DONE ✅

**Overall:** baseline submitted Oct 27 and scored **0.12**. Screenshot still missing.

Split across **2 people**. Kaggle submit is **last** in this phase.

## 1A — Person 1: Competition understanding + data (G.1)

### Understanding
- [x] Summarize task (issue → patch → tests)
- [x] Summarize inputs/state (`/workspace`, issue text, graphs/embeddings)
- [x] Summarize outputs/actions (harness tools + `submit_patch`)
- [x] Summarize official metric (% issues resolved)
- [x] Summarize submission format (zip with root `agent.yaml`)
- [x] Note constraints (allowed models, 12h budget, 1 submit/day, offline sandbox, tool rules)
- [x] Write notes → `reference_docs/competition_notes.md`
- [ ] Re-read live Kaggle **Overview / Data / Rules** page once more before first submit (rules can change)
- [ ] Confirm allowed model list still includes `gemma-4-31b-it-qat-w4a16-ct` (or pick current allowed model)

### Environment + data
- [x] Repo folder structure created
- [x] Notebook `notebooks/group4_gemma4_agent.ipynb`
- [x] Kaggle API auth set (`kaggle auth login` / credentials cached)
- [ ] Accept competition rules on Kaggle for **submissions** (entry shows True but CreateSubmission returned 403)
- [x] Download competition data → `data/raw/` (selective: no snapshots; ~880MB)
- [x] Confirm presence of `tasks.jsonl`, graphs/embeddings, wheels, sample_submission (snapshots skipped)
- [x] Explore 129 public tasks
- [x] Create **fixed** local validation split → `data/splits/local_split.json` (seed=42)
- [x] Document split sizes (n_train / n_val) in experiment log notes
- [ ] (Optional) Smoke-test one snapshot checkout locally

## 1B — Person 2: Baseline agent + package (G.1 / G.2)

### Baseline agent
- [x] Minimal `agent/baseline/agent.yaml` (Gemma 4 + core tools)
- [x] Simple system prompt → `agent/baseline/prompts/system.md`
- [x] Sampling config → `agent/baseline/configs/sampling.yaml`
- [x] Eval budget → `agent/baseline/eval_config.yaml`
- [x] Notebook `notebooks/group4_gemma4_agent.ipynb`
- [x] Package `kaggle_submissions/phase1_baseline/` (`agent.yaml` at zip root)
- [x] Diff baseline vs Kaggle `sample_submission` (sanity check) → `reference_docs/baseline_vs_sample.md`
- [ ] (Optional later) Local harness dry-run on 1–3 val tasks — add `evaluation/` only if needed

### Kaggle — end of Phase 1 (do NOT skip)
- [x] Form / join Kaggle team for this competition (Data266-group4 is on the leaderboard)
- [x] Zip `kaggle_submissions/phase1_baseline/` → upload to Kaggle — scored **0.12** (ref 57713680)
- [x] Wait for score; record **baseline score** (this is the G.6 reference)
- [ ] Screenshot / export submission evidence → `kaggle_submissions/evidence/phase1_baseline.*`
- [x] Append score to `logs/experiments/experiment_log.csv`
- [x] Note public LB position (optional) for later G.6 — best public score remains 0.12 (rank ~2927 on Oct 29)

**Phase 1 exit criteria:** data on disk + real local split + `phase1_baseline/` zipped & submitted + baseline score logged.

---

# PHASE 2 — Parallel experiments (G.3 + G.4) · Nov 2 – Nov 15 · LOCAL DONE ✅

**Overall:** prompting **0.06**; fast_v1 **0.12**; fast_v2 **0.08**; fast_v3 **0.13**; fast_v4 **0.13** (tied). Leaderboard best **0.13**. Do not resubmit scored folders.

Every member must still build **2–3 agent architectures** and get work toward the leaderboard (course rule), even if day-to-day roles rotate.

## 2A — Shared experiment discipline
- [ ] Agree on local metrics: resolve rate, patch-apply rate, localization accuracy
- [ ] Always evaluate on the **same** `data/splits/local_split.json`
- [ ] One shared log: `logs/experiments/experiment_log.csv` (date, run_id, track, change, local metric, Kaggle score, notes)
- [ ] Create tracking chart/table for G.4 (score over time) → `logs/experiments/performance_over_time.md` or CSV
- [ ] Weekly sync: what improved / what failed

## 2B — Track: Prompting (plan–act–verify)
Folder: `kaggle_submissions/phase2_prompting_v1/` (scored; do not zip again)
- [x] Hypothesis / NOTES written
- [x] Updated prompts + agent.yaml
- [ ] Local eval on val split (optional harness)
- [x] Log row in experiment_log.csv
- [x] Kaggle submit Oct 28 — scored **0.06**. Do not resubmit.

## 2C — Track: Retrieval (code graphs + embeddings)
Folder: `kaggle_submissions/phase2_retrieval_v2/`
- [x] Hypothesis / NOTES written
- [x] Cookbook A/C/D gates + think 256
- [x] Nov 3 dry-run 4/5 (14371 params-only)
- [ ] Local eval on val split (optional harness)
- [x] Log row in experiment_log.csv
- [ ] Hold Kaggle submit until 14371 PASS / score > 0.13

## 2D — Track: Tools / multi-agent
Folder: `kaggle_submissions/phase2_multagent_v1/`
- [x] Hypothesis / NOTES written
- [x] Read-only analyzer + coder
- [x] Oct 29: coder and analyzer rewritten onto the fast loop; analyzer shell removed
- [ ] Local eval on val split (optional harness)
- [x] Log row in experiment_log.csv
- [ ] Hold the Kaggle submit until `phase2_fast_v1` scores above 0.12

## 2E — Track: LoRA (optional — scaffold only)
Folder: `experiments/lora/` (not a submit package yet)
- [x] Scaffold NOTES + stub
- [ ] Confirm LoRA still allowed under current rules
- [ ] Train PEFT adapter when prompting/tools plateau
- [ ] Package into a kaggle_submissions/phase* folder + zip if used

## 2F — Kaggle during Phase 2
- [x] Prompting submitted Oct 28 — **0.06** (below baseline)
- [x] Fast_v1 submitted — **0.12** (tied baseline)
- [x] Fast_v2 submitted Oct 30 — **0.08** (ref 57823607). Do not resubmit.
- [x] Fast_v3 submitted Oct 31 — **0.13** (ref 57859685). Do not re-upload.
- [x] Fast_v4 submitted Nov 2 — **0.13** (tied v3). Do not re-upload.
- [ ] Next LB zip only with a real lever above v3/v4 (14371 complete alias or new strategy).
- [ ] After scores: save screenshots → `kaggle_submissions/evidence/` (create files when needed)
- [ ] Evidence saved for each meaningful submit
- [ ] Each member: record 2–3 architectures they personally built (for contribution table)

### Member architecture tracker (course: 2–3 each)

| Member | Arch 1 | Arch 2 | Arch 3 | Submitted? |
|---|---|---|---|---|
| Ameya Satish Khond | | | | |
| Centhurvelan Ramalingam Sakthivel | | | | |
| Naga Sai Haritha Gottumukkala | | | | |
| Prathmesh Mankar | | | | |
| Rajesh Paruchuri | | | | |
| Ritika Mukesh Neema | Correctness gate (shared): `phase2_fast_v5/` Kaggle dry-run / iterate | | | Shared with Sneha; GPU dry-run pending |
| Sneha Singh | Fast loop: `phase2_fast_v1`→`v4` (LB best **0.13**) | Correctness gate (shared): `phase2_fast_v5/` agent/prompt build | Retrieval: `phase2_retrieval_v2/` + multi-agent scaffold | v3/v4 ✅; v5 + retrieval pending GPU |
| Tejas Nandkishor Sawant | | | | |

---

# PHASE 3 — Merge + error analysis (G.3 + G.4) · Nov 16 – Nov 25

- [ ] Compare Phase 2 tracks side-by-side on same val split
- [ ] Pick best components → merged agent under `agent/` (or `agent/final_candidate/`)
- [ ] Ablation: confirm merged > each piece alone (or document why not)
- [ ] Error taxonomy on failures:
  - [ ] Localization errors
  - [ ] Bad edits / wrong patch
  - [ ] Failing tests / incomplete fix
  - [ ] Budget / timeout / context overflow
- [ ] Write analysis → `logs/experiments/error_analysis.md`
- [x] **Document ≥1 failed / ineffective approach** (required for full G.3) → `logs/experiments/failed_approach.md`
- [ ] Continue Kaggle submits; save evidence
- [ ] Update performance-over-time chart
- [ ] Kaggle **entry + team merger deadline: Nov 25** — confirm team finalized on Kaggle

---

# PHASE 4 — Final package (G.5 + G.6) · Nov 26 – Dec 2

## 4A — Final Kaggle
- [ ] Final tuning of merged agent
- [ ] Package final best agent folder → zip → upload
- [ ] Submit before **Dec 2, 2026 23:59 UTC**
- [ ] Select final submission(s) on Kaggle (if competition allows 2 picks)
- [ ] Record **best score by course cutoff** + evidence → `kaggle_submissions/evidence/best_result.*`
- [ ] Record improvement vs Phase 1 baseline (absolute + %) for G.6 Part B
- [ ] Note class standing within same competition (G.6 Part A) when known

## 4B — Final report
Path: `reports/report.md`
- [ ] Problem + competition summary (reuse G.1 notes)
- [ ] Data/environment processing
- [ ] Model/agent design (baseline → final)
- [ ] Training/optimization (prompts, tools, LoRA if used)
- [ ] Experiments table (from experiment log)
- [ ] Results (local + Kaggle) with figures
- [ ] Challenges, trade-offs, compute/resource constraints
- [ ] Lessons learned
- [ ] Concrete future improvements
- [ ] **Contribution table** (every member: responsibilities + work completed)
- [ ] References
- [ ] Export PDF / required course format

## 4C — Reproducibility package
- [ ] Code/notebooks/scripts needed to reproduce final approach in repo
- [ ] Clear README section: how to rebuild zip + how experiments were logged
- [ ] Pin configs used for best score (commit hash / tag)

---

# PHASE 5 — Presentation + peer review (G.5) · Early Dec

- [ ] Slides → - [ ] Demo plan (agent config walkthrough and/or result plots)
- [ ] All **8 members** speak / participate
- [ ] Stay within time limit
- [ ] Practice once as a group
- [ ] Each member submits **Term Project Peer Review** form (rate other 7)
- [ ] Archive slides PDF in 
---

# Cross-cutting checklist (easy to miss)

## Kaggle ops (entire semester)
- [ ] Competition rules accepted
- [ ] Team created / seats decided
- [ ] Baseline submit + score (Phase 1 end)
- [ ] Regular submits (Phase 2–4), not only at the end
- [ ] Submission evidence folder kept current (`kaggle_submissions/evidence/`)
- [ ] Experiment log has every meaningful run
- [ ] Performance-over-time table/chart for G.4
- [ ] Best score + baseline delta documented for G.6
- [ ] Monitor official page for rule/timeline/compute changes
- [ ] Final submit before Dec 2

## Course deliverables (suggested list from brief)
- [x] One-page project proposal
- [ ] Reproducible code / notebooks / agent configs
- [ ] Experiment log (baseline, changes, failures, results)
- [ ] Final report (`reports/report.md`) + contribution table
- [ ] Kaggle submission history + best-result evidence
- [ ] Final presentation (+ demo if appropriate)
- [ ] Individual peer review forms (×8)

## Repo hygiene
- [x] `GROUP_STATUS.md` (this file)
- [x] `PROJECT_PLAN.md`
- [x] `README.md`
- [ ] `.gitignore` covers large data/snapshots/adapters if needed
- [ ] Do not commit huge `data/raw/snapshots` or large LoRA weights without team agreement
- [ ] Tag release `baseline-v1` after first scored Kaggle submit
- [ ] Tag release `final` for best course-cutoff submit

---

# Current focus (next 3 actions)

1. **fast_v5** ready: hard 4-file alias gate + think 256. Open `notebooks/group4_kaggle_5task_dryrun.ipynb`, set `SUBMISSION = 'phase2_fast_v5'` in Cell 1, run on Kaggle. Upload zip **only if `14371` PASS**.
2. **retrieval_v2** dry-run 4/5 (14371 params-only). Prompt hardened with FORBIDDEN submit gate. Re-run dry-run after GPU quota resets; upload if 5/5.
3. **Do not re-upload** prompting (0.06), fast_v1 (0.12), fast_v2 (0.08), fast_v3 (57859685), fast_v4 (0.13).

**Onboarding:** [README — Setup](README.md#20-first-time-setup-new-teammate) · [Kaggle §0.1](README.md#01-kaggle--team-submit--update-status)
