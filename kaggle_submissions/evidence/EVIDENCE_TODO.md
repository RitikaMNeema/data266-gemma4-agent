# Evidence Checklist

Screenshots for course grading (G.2 / G.4).

## Group 4 (one course team)

Course work is **one Group 4**. Kaggle caps teams at **5**, so we use two Kaggle teams split equally (**4 + 4**, Data266-group4-A / B) — platform logistics only, not two course teams. See README §0.1.

**Public best:** **0.18**. **Final standing (private leaderboard, Dec 2):** Data266-group4-A **#901** (0.17, up 2,395; final pick v10), Data266-group4-B #4,378 (0.13). Screenshot: [`private_leaderboard_final_dec2.png`](private_leaderboard_final_dec2.png). **Top DATA 266 class team on the private leaderboard** (next: GROUP_PROGRAMMING_07_b #1,096, 0.17): [`private_leaderboard_class_teams_dec2.png`](private_leaderboard_class_teams_dec2.png). Final public leaderboard: B #2,164 of 7,238 (0.18), A #3,296 (0.17). Class teams on the final leaderboard: [`leaderboard_class_teams_final_2026-12-02.csv`](leaderboard_class_teams_final_2026-12-02.csv) (the Dec 1 file `leaderboard_class_teams_2026-12-01.csv` matched only team names containing "DATA266"/"SJSU" and missed the GROUP_PROGRAMMING_* class teams).

## All agents + score

| Agent | Architecture | Score |
|---|---|---|
| `phase1_baseline` | Baseline | **0.12** (ref 57713680) |
| `phase2_prompting_v1` | Structured CoT | 0.06 (ref 57749125) |
| `phase2_fast_v1` | Fast loop | **0.12** (ref 57789284) |
| `phase2_fast_v2` | Fast loop | 0.08 (ref 57823607) |
| `phase2_fast_v3` | Fast loop | **0.13** (ref 57859685) |
| `phase2_fast_v4` | Fast loop | **0.13** (ref 57910852) |
| `phase2_retrieval_v2` | Graph retrieval | **0.12** (ref 58038995; first try 58015858 no score) |
| `phase2_multagent_v1` | Multi-agent | **0.08** (ref 58080069) |
| `phase2_lora_v1` | LoRA | **0.10** (ref 58147267; timeout 58114338) |
| `phase2_budgetfit_v1` | Budget-Fit | **0.13** (ref 58324324) |
| `phase2_budgetfit_v2` | Budget-Fit | **0.12** (ref 58360550) |
| `phase2_ritika_names_first_v1` | Names-first (Ritika arch 1) | **0.12** (ref 57992173) |
| `phase2_ritika_pipeline_v1` | Sequential pipeline (Ritika arch 2) | **0.13** (ref 58212197) |
| `phase2_ritika_ensemble_v1` | Parallel ensemble (Ritika arch 3) | **0.10** (ref 58246143) |
| `phase2_ritika_pipeline_budget45` | Pipeline, 4.5 min / 26 calls | **0.13** (ref 58261221) |
| `phase2_ritika_pipeline_v2` | Pipeline, reproduce-first | **0.01** (ref 58288232) |
| `phase2_budgetfit_v9` | Budget-Fit + batching | **0.17** (ref 58405808) |
| `phase2_budgetfit_v10` | Budget-Fit, prompt rewrite | **0.17** (ref 58449389); rerun **0.13** (ref 58534768) |
| `phase2_budgetfit_v11` | Budget-Fit, v10 + localization rules | **0.15** (ref 58495968) |
| `phase2_budgetfit_v12` | Budget-Fit, v10 + broken-call recovery | **0.15** (ref 58597328) |
| `phase2_ameya_budgetfit_v1` | Budget-Fit single agent (Ameya arch 1) | **0.17** (ref 58487702) |
| `phase2_ameya_budgetfit_v2` | Budget-Fit + cookbooks / no write_file (Ameya arch 2) | **0.15** (ref 58536963) |
| `phase2_ameya_budgetfit_v3` | Budget-Fit v10 resubmit (files = `phase2_budgetfit_v10`) | **0.18** (ref 58757014) — Group 4 public best |
| `phase2_ameya_staticgate_v4` | Static-analysis gate (Ameya) | **0.15** (ref 58963575) |
| `phase2_ameya_surgical_v5` | Surgical minimal-diff (Ameya) | not submitted yet |
| `phase2_rajesh_verify_loop_v1` | Patch verification loop (Rajesh arch 2) | **0.15** (ref 58849093) |
| `phase2_rajesh_critic_v1` | Post-edit critic (Rajesh arch 3) | not submitted (val18 6/17, 7 polluted patches) |
| `phase2_rajesh_critic_v2` | Post-edit critic v2 (Rajesh arch 3) | pending (ref 59180216) |
| `phase2_naga_selfcheck_v1` | Final diff self-check (Naga arch 1) | **0.13** (ref 58966243); score recorded by merged PR #27 |
| `phase2_naga_revert_retry_v2` | Bounded safe revert-and-retry (Naga arch 2) | **0.13** (ref 59032229); local `val18` negative and separate |
| `phase2_prathamesh_verify_loop_v1` | Verify loop (Prathamesh) | **0.13** (ref **58636107**, Nov 20) |
| `phase2_prathamesh_static_v1` / `diffguard_v1` | Static / diff-guard (Prathamesh) | not submitted (on `main`) |
| `phase2_prathamesh_lean_v1` | Lean Schema Budget-Fit (Prathamesh arch 4) | **0.17** (ref **59115368**, Nov 29) |
| `phase2_tejas_verify_loop_v1` | Patch verification loop (Tejas) | **0.10** (ref 58326657) |
| `phase2_lora_v2` | LoRA v2 (Phase 4) | not submitted (PR #17; A/B local in progress) |
| `phase2_centhurvelan_deadline_loop_v1` | Deadline loop v1  | **0.08** (Kaggle ref 59168189) |
| `phase2_centhurvelan_adaptive_v1` | Adaptive routing agent | **0.15** (Kaggle ref 59220482; private 0.13) |

### Submissions screenshot

All scored LB submits (proof for table above):

<img src="kaggle_submissions_all_nov4.webp" alt="Kaggle submissions" width="720" />

Updated Nov 22 (Ritika's submissions through budgetfit_v12; v10 0.17 selected for final scoring):

<img src="kaggle_submissions_nov22.png" alt="Kaggle submissions Nov 22" width="720" />

Updated Nov 30 (Kaggle submissions page, all teams' scored submits):

<img src="kaggle_submissions_nov30.jpg" alt="Kaggle submissions Nov 30" width="720" />

Final picks, Data266-group4-A (Dec 1): **2/2 selected — `phase2_budgetfit_v10` (0.17) and `phase2_budgetfit_v9` (0.17)**:

Final private leaderboard (Dec 2): **Data266-group4-A #901 (0.17)**, Data266-group4-B #4,378 (0.13):

<img src="private_leaderboard_class_teams_dec2.png" alt="Final private leaderboard, class teams: Data266-group4-A #901 is the highest" width="720" />

<img src="private_leaderboard_final_dec2.png" alt="Final private leaderboard Dec 2: Data266-group4-A #901 with 0.17, Data266-group4-B #4378 with 0.13" width="720" />

<img src="team_a_final_picks_dec1.png" alt="Team A final picks Dec 1: budgetfit_v10 and budgetfit_v9 selected" width="720" />

Final picks, Data266-group4-B: the Nov 30 screenshot above shows 0/2 selected, so Kaggle auto-selects its highlighted candidates, `final_reproducible_v3` (0.18) and `final_reproducible_v1` (0.17).

---

## All agents (build → run → score)

| Agent | Architecture | Built by | Ran / submitted by | Submit date | Score | Kaggle notebook URL | Version |
|---|---|---|---|---|---|---|---|
| `phase1_baseline` | Baseline | Sneha | Ritika | Oct 27 | **0.12** (ref 57713680) | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/4 | 4 |
| `phase2_prompting_v1` | Structured CoT | Sneha | Ritika | Oct 28 | 0.06 (ref 57749125) | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/6 | 6 |
| `phase2_fast_v1` | Fast loop | Sneha | Sneha | Oct 29–30 | **0.12** (ref 57789284) | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/11 | 11 |
| `phase2_fast_v2` | Fast loop | Sneha | Sneha | Oct 30 | 0.08 (ref 57823607) | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/18 | 18 |
| `phase2_fast_v3` | Fast loop | Sneha | Sneha | Oct 31 | **0.13** (ref 57859685) | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/25 | 25 |
| `phase2_fast_v4` | Fast loop | Sneha | Sneha | Nov 2 | **0.13** (ref 57910852) | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/35 | 35 |
| `phase2_retrieval_v2` | Graph retrieval | Sneha | Sneha | Nov 5–6 | **0.12** (ref 58038995) | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/40 | 40 |
| `phase2_multagent_v1` | Multi-agent | Rajesh | Sneha | Nov 6 | **0.08** (ref 58080069) | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/62 | 62 |
| `phase2_lora_v1` | LoRA | Sneha | Sneha | Nov 8–9 | **0.10** (ref 58147267) | https://www.kaggle.com/code/snehasjsu/group4-lora-ab/versions/23 | 23 |
| `phase2_budgetfit_v1` | Budget-Fit | Sneha | Sneha | Nov 13–14 | **0.13** (ref 58324324) | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/45 | 45 |
| `phase2_budgetfit_v2` | Budget-Fit | Sneha | Sneha | Nov 14–15 | **0.12** (ref 58360550) | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/45 | 45 |
| `phase2_ritika_names_first_v1` | Names-first (arch 1) | Ritika | Ritika | Nov 4 | **0.12** (ref 57992173) | https://www.kaggle.com/code/ritikamukeshneema/group4-dryrun-names-first-v1 | 3 |
| `phase2_ritika_pipeline_v1` | Sequential pipeline (arch 2) | Ritika | Ritika | Nov 10 | **0.13** (ref 58212197) | https://www.kaggle.com/code/ritikamukeshneema/group4-dryrun-pipeline-v1 · val18: https://www.kaggle.com/code/ritikamukeshneema/group4-val18-pipeline-v1 | latest |
| `phase2_ritika_ensemble_v1` | Parallel ensemble (arch 3) | Ritika | Ritika | Nov 11 | **0.10** (ref 58246143) | https://www.kaggle.com/code/ritikamukeshneema/group4-dryrun-ensemble-v1 | latest |
| `phase2_ritika_pipeline_budget45` | Pipeline, 4.5 min / 26 calls | Ritika | Ritika | Nov 12 | **0.13** (ref 58261221) | https://www.kaggle.com/code/ritikamukeshneema/group4-val18-pipeline-budget45 | latest |
| `phase2_ritika_pipeline_v2` | Pipeline, reproduce-first | Ritika | Ritika | Nov 13 | **0.01** (ref 58288232) | https://www.kaggle.com/code/ritikamukeshneema/group4-val18-pipeline-v2 | latest |
| `phase2_budgetfit_v9` | Budget-Fit + batching | Ritika | Ritika | Nov 16 | **0.17** (ref 58405808) | https://www.kaggle.com/code/ritikamukeshneema/group4-val32-budgetfit-v9 | latest |
| `phase2_budgetfit_v10` | Budget-Fit, prompt rewrite | Ritika | Ritika | Nov 17 | **0.17** (ref 58449389) | https://www.kaggle.com/code/ritikamukeshneema/group4-val32-budgetfit-v10 | latest |
| `phase2_budgetfit_v11` | Budget-Fit, v10 + localization rules | Ritika | Ritika | Nov 18 | **0.15** (ref 58495968) | https://www.kaggle.com/code/ritikamukeshneema/group4-val32-budgetfit-v11 | latest |
| `phase2_budgetfit_v10 (rerun)` | Budget-Fit, identical files | Ritika | Ritika | Nov 19 | **0.13** (ref 58534768) | https://www.kaggle.com/code/ritikamukeshneema/group4-val32-budgetfit-v10 | latest |
| `phase2_budgetfit_v12` | Budget-Fit, v10 + broken-call recovery | Ritika | Ritika | Nov 20 | **0.15** (ref 58597328) | https://www.kaggle.com/code/ritikamukeshneema/group4-val32-budgetfit-v12 | latest |
| `phase2_budgetfit_v9 (rerun)` | Budget-Fit, identical files | Ritika | Ritika | Nov 23 | **0.15** (ref 58751212) | https://www.kaggle.com/code/ritikamukeshneema/group4-val32-budgetfit-v9 | latest |
| `phase2_ameya_budgetfit_v1` | Budget-Fit (arch 1) | Ameya | Ameya | Nov 18 | **0.17** (ref 58487702) | — | — |
| `phase2_ameya_budgetfit_v2` | Budget-Fit, cookbooks (arch 2) | Ameya | Ameya | Nov 19 | **0.15** (ref 58536963) | — | — |
| `phase2_ameya_budgetfit_v3` | Budget-Fit v10 resubmit | Ameya | Ameya | Nov 23 | **0.18** (ref 58757014); dry-run 2/5 | https://www.kaggle.com/code/ameya0/group4-kaggle-5task-dryrun/versions/3 | 3 |
| `phase2_ameya_staticgate_v4` | Static gate | Ameya | Ameya | Nov 26 | **0.15** (ref 58963575); dry-run 3/5 | https://www.kaggle.com/code/ameya0/group4-kaggle-5task-dryrun/versions/5 | 5 |
| `phase2_ameya_surgical_v5` | Surgical minimal-diff | Ameya | — | Nov 28 | not submitted; dry-run 2/5 | https://www.kaggle.com/code/ameya0/group4-kaggle-5task-dryrun/versions/4 | 4 |
| `phase2_rajesh_verify_loop_v1` | Patch verification loop (Rajesh arch 2) | Rajesh | Rajesh | Nov 24 | **0.15** (ref 58849093); val18 8/17 | https://www.kaggle.com/code/rajeshparuchuri/group4-val18-rajesh-verify-loop-v1 | 3 |
| `phase2_rajesh_critic_v1` | Post-edit critic (Rajesh arch 3) | Rajesh | — (dry-run only) | — | not submitted; val18 6/17, 7/17 patches ship scratch files | https://www.kaggle.com/code/rajeshparuchuri/group4-val18-rajesh-critic-v1 | latest |
| `phase2_rajesh_critic_v2` | Post-edit critic v2 (Rajesh arch 3) | Rajesh | Rajesh | Nov 30 | pending (ref 59180216); val18 9/17, 0 polluted | https://www.kaggle.com/code/rajeshparuchuri/group4-val18-rajesh-critic-v1 | latest (v2 import) |
| `phase2_naga_selfcheck_v1` | Final diff self-check (Naga arch 1) | Naga | Naga (Data266-group4-A) | Nov 26 | **0.13** (ref 58966243); score recorded by merged PR #27 | [`naga_submissions_api_2026-11-29.csv`](naga_submissions_api_2026-11-29.csv) | — |
| `phase2_naga_revert_retry_v2` | Bounded safe revert-and-retry (Naga arch 2) | Naga | Naga (Data266-group4-A) | Nov 28 | **0.13** (ref 59032229); local `val18` result remains separate | [`naga_submissions_api_2026-11-29.csv`](naga_submissions_api_2026-11-29.csv) | — |
| `phase2_prathamesh_verify_loop_v1` | Patch verification (Prathamesh arch 1) | Prathmesh | Prathmesh | Nov 20 | **0.13** (ref **58636107**) | below v10 | — |
| `phase2_prathamesh_static_v1` | Static analysis (Prathamesh arch 2) | Prathmesh | — | — | not submitted; on `main` | — | — |
| `phase2_prathamesh_diffguard_v1` | Diff-guard (Prathamesh arch 3) | Prathmesh | — | — | not submitted; on `main` | — | — |
| `phase2_prathamesh_lean_v1` | Lean Schema Budget-Fit (Prathamesh arch 4) | Prathmesh | Prathmesh | Nov 29 | **0.17** | **59115368** | ties v9/v10; on `main` (PR #41) |
| `phase2_tejas_verify_loop_v1` | Patch verification (Tejas arch 1) | Tejas | Tejas | Nov 13 | **0.10** (ref 58326657) | — | — |
| `phase2_tejas_loop_refiner_v1` | Asymmetric LoopAgent (Tejas arch 2) | Tejas | Tejas | Nov 27 | no score: Notebook Timeout (ref 59032526) | — | — |
| `phase2_lora_v2` | LoRA v2 (Budget-Fit v10 base) | Ritika | — | — | not submitted; Phase 4 A/B in progress (PR #17) | — | — |
| `phase2_centhurvelan_deadline_loop_v1` | Deadline loop v1 | Centhur | Sneha | Nov 30 | Centhur had no Kaggle submit access; team submitted zip on his behalf — **0.08** (Kaggle ref 59168189);   | API submission record | — |

Note: dry-runs use `notebooks/group4_kaggle_5task_dryrun.ipynb` with only Cell 1 changed (`SUBMISSION=...`). LB submits were packaged via API. Dry-run scores are 5-task local tests, not LB.

**Version:** notebook Save `N` used **before we packaged that agent's zip**. Full link = notebook URL + `/versions/N`.
For Ritika's rows, "latest" = the notebook's most recent saved run, which is the run that tested that agent (each notebook tests one agent; the Kaggle API does not return version numbers). Local results per notebook: `logs/experiments/val18_task_set.md` (pipeline/names-first) and each agent's `NOTES.md` (Budget-Fit val32).

Day-by-day history → `logs/experiments/experiment_log.csv` · `logs/experiments/performance_over_time.md`

Authenticated Kaggle API evidence for Naga's two official submissions was exported on 2026-11-29 from account `gnagasaiharitha` with `kaggle competitions submissions gemma-4-developer-agent --csv`. The exact two API rows are preserved in [`naga_submissions_api_2026-11-29.csv`](naga_submissions_api_2026-11-29.csv); no screenshot was synthesized.

---
