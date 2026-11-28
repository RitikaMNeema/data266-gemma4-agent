# Group 4 — Status

**Repo:** https://github.com/RitikaMNeema/data266-gemma4-agent  
**Competition:** [Gemma 4 Developer Agent](https://www.kaggle.com/competitions/gemma-4-developer-agent)  
**Deadlines:** course baseline Nov 1 · Kaggle final Dec 2, 2026 · **Last updated:** 2026-11-25 (PST)

Live status only. Plan → [`PROJECT_PLAN.md`](PROJECT_PLAN.md) · Architectures (2–3 each) → [`logs/experiments/member_architectures.md`](logs/experiments/member_architectures.md) · Experiments → [`logs/experiments/experiment_log.csv`](logs/experiments/experiment_log.csv) · Evidence → [`kaggle_submissions/evidence/EVIDENCE_TODO.md`](kaggle_submissions/evidence/EVIDENCE_TODO.md)

**Data:** selective ~880 MB → `data/raw/` (skip `snapshots/` ~21 GB). See [README §2.4](README.md#24-competition-data--required-team).

---

## Scoreboard (G.1–G.6)

| ID | Component | Marks | Status | What's pending |
|---|---|---|---|---|
| G.1 | Competition understanding + setup | 5 | 🟡 | Re-check live Kaggle Overview/Rules |
| G.2 | Data/env + baseline | 5 | 🟢 0.12 | Evidence screenshot ✅ |
| G.3 | Experiments | 5 | 🟢 Group 4 best **0.18** (team B) / **0.17** (team A) | 11 distinct architectures; best agent = budgetfit_v10 (Ritika); its draws 0.17 / 0.13 / 0.18 |
| G.4 | Kaggle tracking | 5 | 🟡 | Team A screenshot Nov 22 ✅; team B screenshot TODO (Ameya) |
| G.5 | Report + presentation | 5 | ⚪ | `reports/report.md` + slides |
| G.6 | Ranking vs baseline | 10 | ⚪ | vs baseline 0.12: team A **0.17**, team B **0.18**; final = private LB of each team's 2 picks |
| | **Total** | **35** | | |

---

## Kaggle submits

After each score: update this table + `experiment_log.csv` + `EVIDENCE_TODO.md`. **1 submit / day.**

| Folder | Architecture | Score | Built by | Submitted by | Date | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `phase1_baseline/` | Baseline | **0.12** | Sneha | Ritika | Oct 27 | do not resubmit |
| `phase2_prompting_v1/` | Structured CoT | 0.06 | Sneha | Ritika | Oct 28 | do not resubmit |
| `phase2_fast_v1/` | Fast loop | **0.12** | Sneha | Sneha | Oct 29–30 | do not resubmit |
| `phase2_fast_v2/` | Fast loop | 0.08 | Sneha | Sneha | Oct 30 | do not resubmit |
| `phase2_fast_v3/` | Fast loop | **0.13** | Sneha | Sneha | Oct 31 | ref 57859685 |
| `phase2_fast_v4/` | Fast loop | **0.13** | Sneha | Sneha | Nov 2 | tied v3 |
| `phase2_retrieval_v2/` | Graph retrieval | **0.12** | Sneha | Sneha | Nov 5–6 | ref **58038995**; do not resubmit |
| `phase2_multagent_v1/` | Multi-agent | **0.08** | Rajesh | Sneha | Nov 6 | below fast 0.13; do not resubmit |
| `phase2_lora_v1/` | LoRA | **0.10** | Sneha | Sneha | Nov 8–9 | ref **58147267** (5m/30); below fast 0.13; prior 7m zip timeout **58114338**; do not resubmit |
| `phase2_ritika_names_first_v1/` | Names-first (Ritika arch 1: single agent) | **0.12** | Ritika | Ritika | Nov 4 | ref 57992173; dry-run 4/5 |
| `phase2_ritika_pipeline_v1/` | Pipeline (Ritika arch 2: locator → fixer → reviewer) | **0.13** | Ritika | Ritika | Nov 10 | ref 58212197; val18 7/17 |
| `phase2_ritika_ensemble_v1/` | Ensemble (Ritika arch 3: 3 parallel locators → fixer) | **0.10** | Ritika | Ritika | Nov 11 | ref 58246143; ParallelAgent crash on 1/5 dry-run tasks; do not resubmit |
| `phase2_ritika_pipeline_budget45/` | Pipeline, 4.5 min / 26 calls | **0.13** | Ritika | Ritika | Nov 12 | ref 58261221; val18 8/17; no lift vs 6 min |
| `phase2_ritika_pipeline_v2/` | Pipeline, reproduce-first fixer | **0.01** | Ritika | Ritika | Nov 13 | ref 58288232; val18 8/17 but broken on LB (likely shared `/tmp/repro.py` across concurrent tasks); **do not resubmit v2/v3** |
| `phase2_budgetfit_v1/` | Budget-Fit | **0.13** | Sneha | Sneha | Nov 13–14 | tied fast 0.13; no lift; do not resubmit identical v1 |
| `phase2_budgetfit_v2/` | Budget-Fit | **0.12** | Sneha | Sneha | Nov 14–15 | prompt-only v2; below v1 0.13; do not resubmit |
| `phase2_budgetfit_v9/` | Budget-Fit + batching rule | **0.17** | Ritika | Ritika (team A) | Nov 16 | ref 58405808; **team A best**; rerun **0.15** (ref 58751212, Nov 23); val32 16/32 |
| `phase2_budgetfit_v10/` | Budget-Fit, prompt rewrite | **0.17** | Ritika | Ritika (team A) | Nov 17 | ref 58449389; **team A best**; rerun 0.13 (ref 58534768); same files scored **0.18** on team B (Ameya v3); val32 16/32 |
| `phase2_budgetfit_v11/` | Budget-Fit, v10 + 4 localization rules | **0.15** | Ritika | Ritika | Nov 18 | ref 58495968; val32 15/32 (5 empty); below v10, do not build on |
| `phase2_budgetfit_v13/` | Budget-Fit, v10 + sweep + compare-with-issue (Phase 3 candidate) | not submitted | Ritika | — | — | val32 14/32, 5 empty; rejected; see `merge_decision.md` |
| `phase2_ameya_budgetfit_v1/` | Budget-Fit single agent (Ameya arch 1) | **0.17** | Ameya | Ameya (team B) | Nov 18 | ref **58487702**; local zip validation PASS |
| `phase2_ameya_budgetfit_v2/` | Budget-Fit + cookbooks / no write_file (Ameya arch 2) | **0.15** | Ameya | Ameya (team B) | Nov 19 | ref **58536963**; no lift vs v1; do not resubmit |
| `phase2_ameya_budgetfit_v3/` | Budget-Fit v10 resubmit (files identical to `phase2_budgetfit_v10`) | **0.18** | Ritika (v10); packaged by Ameya | Ameya (team B) | Nov 23 | ref **58757014**; **team B best / Group 4 high**; a fourth draw of the v10 agent; local zip validation PASS |
| `phase2_ameya_staticgate_v4/` | Static-analysis gate (Ameya) | **0.15** | Ameya | Ameya | Nov 26 | ref **58963575**; below v3 (0.18); folder renamed from `staticgate_v1` |
| `phase2_ameya_surgical_v5/` | Surgical minimal-diff (Ameya) | not submitted | Ameya | — | — | submit when a daily slot is free; folder renamed from `surgical_v1` |
| `phase2_rajesh_verify_loop_v1/` | Patch verification loop (Rajesh arch 2) | pending | Rajesh | Rajesh (team B) | Nov 24 | ref 58849093; val18 8/17 (ties v9), 0 polluted |
| `phase2_rajesh_critic_v1/` | Post-edit critic (Rajesh arch 3) | not submitted | Rajesh | — | — | val18 6/17, 7 polluted (scratch repro files); first run 0/17 = YAML bug, fixed b12f615 |

## Naga paired smoke evaluations (not leaderboard submissions)

These four rows are separate stochastic `smoke5` comparisons against `phase2_fast_v3`. They are not Kaggle leaderboard scores and are not directly comparable with the official 0.12 baseline or the 0.17 `budgetfit_v9` result.

| Date | Candidate | Run ID | Candidate | fast_v3 | Runtime evidence | Preserved evidence |
|---|---|---|---:|---:|---|---|
| Nov 23 | `phase2_naga_selfcheck_v1` historical | `20261123T092803Z` | **3/4** | 2/4 | candidate mean 140.5 s/task; full notebook runtime not preserved | executed notebook only, SHA-256 `9e85c19598d31ffaf88cb135f491131d4e8b9bf3d774cfc8b553155a92d901ff`; original raw ZIP unavailable |
| Nov 23 | `phase2_naga_revert_retry_v1` | `20261123T111228Z` | **1/4** | 3/4 | notebook log 2362.01 s; candidate mean 226.67 s/task | complete ZIP SHA-256 `f5bb0edf590003ebaa7064ca2169b18f3c13a041aa9983cd8a2d44267b4db40e` |
| Nov 23 | `phase2_naga_revert_retry_v2` | `20261123T185407Z` | **3/4** | 2/4 | Kaggle 2195.2 s; candidate mean 180.95 s/task | complete ZIP SHA-256 `8ae8f0526276cbc655c685c975a4213107988127f2c8a17de046e8841aaa5e27` |
| Nov 23 | `phase2_naga_selfcheck_v1` evidence completion | `20261123T194616Z` | **2/4** | 3/4 | notebook log 2222.04 s; candidate mean 216.50 s/task | separate complete ZIP SHA-256 `bdfeced3222667d9afdd26bc94a71dd45bbad2cb5610cb9bce0ebe0efb47126e` |

All four runs used four gold-valid tasks; `fastapi_14186` was excluded after its gold control failed required-test verification. These separate stochastic runs are retained as distinct evidence and are not pooled.

## Naga Architecture 2 deterministic `val18` evaluation (not a leaderboard submission)

The strict offline aggregator accepted six independently preserved batches only after validating their manifests, dependencies, controls, evaluator and architecture hashes, task order, and session completeness.

| Tasks | Task-arm sessions | Complete batches | Infrastructure errors | fast_v3 | Revert-and-Retry v2 | Exact paired p-value | Genuine retry activations |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 17 | 34 | 6/6 | 0 | **9/17 (52.9%)** | **5/17 (29.4%)** | **0.125** | **0** |

Paired outcomes were 5 both-pass, 4 reference-only, 0 candidate-only, and 8 neither. Architecture 2 did not improve on the reference. Because no task completed the defining failure-triggered revert-and-retry sequence, the run evaluates the v2 prompt/package as deployed but does not demonstrate that retry can recover a failed first attempt. No Naga candidate has been submitted to the competition leaderboard.

---

## Kaggle teams

Group 4 competes as **two Kaggle teams** because Kaggle caps a team at **5 members** and the group has 7. The teams cannot be merged (3 + 4 > 5).

| Kaggle team | Members | Public best | Agent | Final picks |
|---|---|---|---|---|
| **Data266-group4-A** | Ritika (leader), Sneha, G. Naga Sai Haritha | **0.17** | `phase2_budgetfit_v9` / `v10` | v10 + v9 |
| **Data266-group4-B** | Ameya, Prathamesh, Rajesh, Tejas | **0.18** | `phase2_ameya_budgetfit_v3` (= v10) | team B to choose |

Each team has its own daily submission, so Group 4 has **2 submits per day** until Dec 2. Repo, report and architectures are shared by the whole group.

## Phase status

| Phase | Window | Status | Pending |
|---|---|---|---|
| 0 Proposal | done | 🟢 | — |
| 1 Baseline | Oct 26 – Nov 1 | 🟢 0.12 | — |
| 2 Experiments | Nov 2 – Nov 15 | 🟢 best **0.17** (budgetfit_v9, v10) | — |
| 3 Merge | Nov 16 – Nov 25 | ✅ Done. `agent/merged/` = v10 (= Ameya v3 files, 0.17 / 0.18); all 8 members' architectures on `main`; merge decision updated Nov 27 | — |
| 4 Final | Nov 26 – Dec 2 | 🟡 in progress | report (`reports/report.md`); each team picks 2 final submissions by Dec 2 |
| 5 Present | Early Dec | ⚪ | slides + peer review |

---

## Current focus

1. Do **not** resubmit multagent / retrieval / prompting / fast_v2 / LoRA / budgetfit v1–v2 / Ameya v2  
2. **Group 4 best 0.18** (team B, `phase2_ameya_budgetfit_v3`, files identical to Ritika's `phase2_budgetfit_v10`). **Team A best 0.17** (`budgetfit_v9` / `v10`). The v10 agent has scored 0.17, 0.13 and 0.18: its level is about 0.16; single draws vary ±0.03.  
3. `agent/merged/` = v10, which is the same agent as Ameya v3, so no merge change is needed. Each team: select its 2 best submissions before Dec 2.  
4. Naga: Architecture 1 and Architecture 2 implementation/evaluation are finalized locally. Architecture 2's six-batch `val18` result was negative (5/17 vs 9/17; p=0.125; 0 genuine retries), so do not claim a gain or propose an Architecture 2 leaderboard submission on this evidence. Keep these local evaluation rates separate from the **0.18** Ameya v3 leaderboard result.
