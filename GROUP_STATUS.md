# Group 4 — Status

**Repo:** https://github.com/RitikaMNeema/data266-gemma4-agent  
**Competition:** [Gemma 4 Developer Agent](https://www.kaggle.com/competitions/gemma-4-developer-agent)  
**Deadlines:** course baseline Nov 1 · Kaggle final Dec 2, 2026 · **Last updated:** 2026-11-24 (PST)  

Live status only. Plan → [`PROJECT_PLAN.md`](PROJECT_PLAN.md) · Architectures (2–3 each) → [`logs/experiments/member_architectures.md`](logs/experiments/member_architectures.md) · Experiments → [`logs/experiments/experiment_log.csv`](logs/experiments/experiment_log.csv) · Evidence → [`kaggle_submissions/evidence/EVIDENCE_TODO.md`](kaggle_submissions/evidence/EVIDENCE_TODO.md)

**Data:** selective ~880 MB → `data/raw/` (skip `snapshots/` ~21 GB). See [README §2.4](README.md#24-competition-data--required-team).

---

## Scoreboard (G.1–G.6)

| ID | Component | Marks | Status | What's pending |
|---|---|---|---|---|
| G.1 | Competition understanding + setup | 5 | 🟡 | Re-check live Kaggle Overview/Rules |
| G.2 | Data/env + baseline | 5 | 🟢 0.12 | Evidence screenshot ✅ |
| G.3 | Experiments | 5 | 🟡 LB **0.18** (Ameya v3) | Ameya v1 0.17 / v2 0.15 / v3 **0.18**; prior Ritika best 0.17 |
| G.4 | Kaggle tracking | 5 | 🟡 | Ameya evidence rows added; screenshot still TODO |
| G.5 | Report + presentation | 5 | ⚪ | `reports/report.md` + slides |
| G.6 | Ranking vs baseline | 10 | ⚪ | Final best vs 0.12 (current high **0.18**) |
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
| `phase2_budgetfit_v9/` | Budget-Fit + batching rule | **0.17** | Ritika | Ritika | Nov 16 | ref 58405808; **team best**; v2 + one prompt bullet; val32 16/32 |
| `phase2_budgetfit_v10/` | Budget-Fit, prompt rewrite | **0.17** | Ritika | Ritika | Nov 17 | ref 58449389; **ties team best**; val32 16/32 |
| `phase2_budgetfit_v11/` | Budget-Fit, v10 + 4 localization rules | **0.15** | Ritika | Ritika | Nov 18 | ref 58495968; val32 15/32 (5 empty); below v10, do not build on |
| `phase2_budgetfit_v13/` | Budget-Fit, v10 + sweep + compare-with-issue (Phase 3 candidate) | not submitted | Ritika | — | — | val32 14/32, 5 empty; rejected; see `merge_decision.md` |
| `phase2_ameya_budgetfit_v1/` | Budget-Fit precursor (Ameya; later superseded by v3) | **0.17** | Ameya | Ameya | Nov 18 | ref **58487702**; local zip validation PASS |
| `phase2_ameya_budgetfit_v2/` | Budget-Fit precursor no-lift (Ameya) | **0.15** | Ameya | Ameya | Nov 19 | ref **58536963**; no lift vs v1; do not resubmit |
| `phase2_ameya_budgetfit_v3/` | Budget-Fit single agent (Ameya arch 1 — primary, 0.18) | **0.18** | Ameya | Ameya | Nov 23 | ref **58757014**; **current team high**; local zip validation PASS |
| `phase2_ameya_staticgate_v1/` | Static-analysis gate (Ameya arch 2) | not submitted | Ameya | — | — | zip ready; waiting team pending ref 58849093 |
| `phase2_ameya_surgical_v1/` | Surgical minimal-diff (Ameya arch 3) | not submitted | Ameya | — | — | submit after staticgate (1/day) |
| `phase2_rajesh_verify_loop_v1/` | Patch verification loop (Rajesh arch 2) | pending | Rajesh | Rajesh (team B) | Nov 24 | ref 58849093; val18 8/17 (ties v9), 0 polluted |
| `phase2_rajesh_critic_v1/` | Post-edit critic (Rajesh arch 3) | not submitted | Rajesh | — | — | val18 6/17, 7 polluted (scratch repro files); first run 0/17 = YAML bug, fixed b12f615 |

---

## Phase status

| Phase | Window | Status | Pending |
|---|---|---|---|
| 0 Proposal | done | 🟢 | — |
| 1 Baseline | Oct 26 – Nov 1 | 🟢 0.12 | — |
| 2 Experiments | Nov 2 – Nov 15 | 🟢 best **0.17** (budgetfit_v9, v10) | — |
| 3 Merge | Nov 16 – Nov 25 | 🟡 `agent/merged/` still v10 (0.17); Ameya v3 **0.18** logged | confirm Kaggle team by Nov 25; consider merge update |
| 4 Final | Nov 26 – Dec 2 | ⚪ | final submit + report |
| 5 Present | Early Dec | ⚪ | slides + peer review |

---

## Current focus

1. Do **not** resubmit multagent / retrieval / prompting / fast_v2 / LoRA / budgetfit v1–v2 / Ameya v2  
2. **Ameya arch 1 (primary) = `phase2_ameya_budgetfit_v3` @ 0.18** (ref 58757014). Arch 2=staticgate, arch 3=surgical (queued).** Prior best 0.17: Ritika budgetfit_v9/v10 and Ameya v1. Ameya v2 scored 0.15.  
3. Phase 3: Ameya evidence/eval rows logged; `agent/merged/` on main is still v10 (0.17) — team should decide whether to retarget merge to Ameya v3 before Phase 4
