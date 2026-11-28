# Evidence Checklist

Screenshots for course grading (G.2 / G.4).

## Kaggle teams

Group 4 is **two Kaggle teams** (Kaggle allows at most 5 members per team; the group has 7):
- **Data266-group4-A:** Ritika (leader), Sneha, G. Naga Sai Haritha. Public best **0.17**. All rows below without "team B" are team A submissions.
- **Data266-group4-B:** Ameya, Prathamesh, Rajesh, Tejas. Public best **0.18**. Rows marked **team B**.

Proof of team membership: the Team tab of each team (screenshot to add). Team A submissions: `kaggle_submissions_nov22.png`.

## All agents + score

| Agent | Architecture | Score |
|---|---|---|
| `phase1_baseline` | Baseline | **0.12** |
| `phase2_prompting_v1` | Structured CoT | 0.06 |
| `phase2_fast_v1` | Fast loop | **0.12** |
| `phase2_fast_v2` | Fast loop | 0.08 |
| `phase2_fast_v3` | Fast loop | **0.13** |
| `phase2_fast_v4` | Fast loop | **0.13** |
| `phase2_retrieval_v2` | Graph retrieval | **0.12** (ref 58038995) |
| `phase2_multagent_v1` | Multi-agent | **0.08** |
| `phase2_lora_v1` | LoRA | **0.10** (ref 58147267; timeout 58114338) |
| `phase2_budgetfit_v1` | Budget-Fit | **0.13** |
| `phase2_budgetfit_v2` | Budget-Fit | **0.12** |
| `phase2_ritika_names_first_v1` | Names-first (Ritika arch 1) | **0.12** (ref 57992173) |
| `phase2_ritika_pipeline_v1` | Sequential pipeline (Ritika arch 2) | **0.13** (ref 58212197) |
| `phase2_ritika_ensemble_v1` | Parallel ensemble (Ritika arch 3) | **0.10** (ref 58246143) |
| `phase2_ritika_pipeline_budget45` | Pipeline, 4.5 min / 26 calls | **0.13** (ref 58261221) |
| `phase2_ritika_pipeline_v2` | Pipeline, reproduce-first | **0.01** (ref 58288232) |
| `phase2_budgetfit_v9` | Budget-Fit + batching | **0.17** (ref 58405808) |
| `phase2_budgetfit_v10` | Budget-Fit, prompt rewrite | **0.17** (ref 58449389); rerun **0.13** (ref 58534768) |
| `phase2_budgetfit_v11` | Budget-Fit, v10 + localization rules | **0.15** (ref 58495968) |
| `phase2_budgetfit_v12` | Budget-Fit, v10 + broken-call recovery | **0.15** (ref 58597328) |
| `phase2_ameya_budgetfit_v1` | Budget-Fit single agent (Ameya arch 1) | **0.17** (ref 58487702) — team B |
| `phase2_ameya_budgetfit_v2` | Budget-Fit + cookbooks / no write_file (Ameya arch 2) | **0.15** (ref 58536963) — team B |
| `phase2_ameya_budgetfit_v3` | Budget-Fit v10 resubmit (files = `phase2_budgetfit_v10`) | **0.18** (ref 58757014) — **team B**; Group 4 high |
| `phase2_ameya_staticgate_v4` | Static-analysis gate (Ameya) | **0.15** (ref 58963575) |
| `phase2_ameya_surgical_v5` | Surgical minimal-diff (Ameya) | not submitted yet |
| `phase2_rajesh_verify_loop_v1` | Patch verification loop (Rajesh arch 2) | pending (ref 58849093, team B) |
| `phase2_rajesh_critic_v1` | Post-edit critic (Rajesh arch 3) | not submitted (val18 6/17, 7 polluted patches) |

### Rendered evidence table (GitHub, Nov 28)

Screenshot of `EVIDENCE_TODO.md` as rendered on `main`, showing the Ameya Budget-Fit v1/v2/v3 rows and the Rajesh rows. This is a GitHub render of the checklist, **not** a Kaggle leaderboard screenshot, so the Ameya leaderboard screenshot is still pending.

![EVIDENCE_TODO rendered on main](github_evidence_todo_render_nov28.jpg)

### Submissions screenshot

All scored LB submits (proof for table above):

<img src="kaggle_submissions_all_nov4.webp" alt="Kaggle submissions" width="720" />

Updated Nov 22 (Ritika's submissions through budgetfit_v12; v10 0.17 selected for final scoring):

<img src="kaggle_submissions_nov22.png" alt="Kaggle submissions Nov 22" width="720" />

---

## All agents (build → run → score)

| Agent | Architecture | Built by | Ran / submitted by | Submit date | Score | Kaggle notebook URL | Version |
|---|---|---|---|---|---|---|---|
| `phase1_baseline` | Baseline | Sneha | Ritika | Oct 27 | **0.12** | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/4 | 4 |
| `phase2_prompting_v1` | Structured CoT | Sneha | Ritika | Oct 28 | 0.06 | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/6 | 6 |
| `phase2_fast_v1` | Fast loop | Sneha | Sneha | Oct 29–30 | **0.12** | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/11 | 11 |
| `phase2_fast_v2` | Fast loop | Sneha | Sneha | Oct 30 | 0.08 | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/18 | 18 |
| `phase2_fast_v3` | Fast loop | Sneha | Sneha | Oct 31 | **0.13** | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/25 | 25 |
| `phase2_fast_v4` | Fast loop | Sneha | Sneha | Nov 2 | **0.13** | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/35 | 35 |
| `phase2_retrieval_v2` | Graph retrieval | Sneha | Sneha | Nov 5–6 | **0.12** (ref 58038995) | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/40 | 40 |
| `phase2_multagent_v1` | Multi-agent | Rajesh | Sneha | Nov 6 | **0.08** | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/62 | 62 |
| `phase2_lora_v1` | LoRA | Sneha | Sneha | Nov 8–9 | **0.10** (ref 58147267) | https://www.kaggle.com/code/snehasjsu/group4-lora-ab/versions/23 | 23 |
| `phase2_budgetfit_v1` | Budget-Fit | Sneha | Sneha | Nov 13–14 | **0.13** | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/45 | 45 |
| `phase2_budgetfit_v2` | Budget-Fit | Sneha | Sneha | Nov 14–15 | **0.12** | https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/45 | 45 |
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
| `phase2_ameya_budgetfit_v1` | Budget-Fit single agent (Ameya arch 1) | Ameya | Ameya (team B) | Nov 18 | **0.17** (ref 58487702); local zip validation PASS | API direct submit (not group4 dry-run) | — |
| `phase2_ameya_budgetfit_v2` | Budget-Fit + cookbooks / no write_file (Ameya arch 2) | Ameya | Ameya (team B) | Nov 19 | **0.15** (ref 58536963); local zip validation PASS | API direct submit (not group4 dry-run) | — |
| `phase2_ameya_budgetfit_v3` | Budget-Fit v10 resubmit (files = `phase2_budgetfit_v10`) | Ritika (v10); packaged by Ameya | Ameya (team B) | Nov 23 | **0.18** (ref 58757014); local zip validation PASS | API direct submit (not group4 dry-run) | — |
| `phase2_ameya_staticgate_v4` | Static-analysis gate (Ameya) | Ameya | Ameya (team B) | Nov 26 | **0.15** (ref 58963575); local zip validation PASS | API direct submit (not group4 dry-run) | — |
| `phase2_ameya_surgical_v5` | Surgical minimal-diff (Ameya) | Ameya | — | — | not submitted; local zip validation PASS | — | — |
| `phase2_rajesh_verify_loop_v1` | Patch verification loop (Rajesh arch 2) | Rajesh | Rajesh (team B) | Nov 24 | pending (ref 58849093); val18 8/17 | https://www.kaggle.com/code/rajeshparuchuri/group4-val18-rajesh-verify-loop-v1 | 3 |
| `phase2_rajesh_critic_v1` | Post-edit critic (Rajesh arch 3) | Rajesh | — (dry-run only) | — | not submitted; val18 6/17, 7/17 patches ship scratch files | https://www.kaggle.com/code/rajeshparuchuri/group4-val18-rajesh-critic-v1 | latest |

Ameya note: dry-run path for course template is `notebooks/group4_kaggle_5task_dryrun.ipynb` with `SUBMISSION='phase2_ameya_budgetfit_v*'`. LB submits above were packaged via API; 5-task dry-run **not run**. Screenshot of Ameya LB rows: add under `kaggle_submissions/evidence/` when available (do not invent image files).

**Version:** notebook Save `N` used **before we packaged that agent's zip**. Full link = notebook URL + `/versions/N`.
For Ritika's rows, "latest" = the notebook's most recent saved run, which is the run that tested that agent (each notebook tests one agent; the Kaggle API does not return version numbers). Local results per notebook: `logs/experiments/val18_task_set.md` (pipeline/names-first) and each agent's `NOTES.md` (Budget-Fit val32).

Day-by-day history → `logs/experiments/experiment_log.csv` · `logs/experiments/performance_over_time.md`

---

## Naga paired smoke evidence — not leaderboard submissions

All four comparisons used `smoke5` with four gold-valid tasks; `fastapi_14186` was excluded after its gold control failed required-test verification. Scores below must not be compared numerically with official leaderboard results, including the 0.12 baseline and the current 0.18 Ameya v3 team high.

| Candidate / evidence boundary | Run ID | Candidate | fast_v3 | Runtime | Evidence and integrity |
|---|---|---:|---:|---|---|
| Architecture 1 historical, `phase2_naga_selfcheck_v1` | `20261123T092803Z` | **3/4** | 2/4 | candidate mean 140.5 s/task; full notebook runtime not preserved | notebook-only SHA-256 `9e85c19598d31ffaf88cb135f491131d4e8b9bf3d774cfc8b553155a92d901ff`; original raw ZIP unavailable |
| Architecture 2 v1, `phase2_naga_revert_retry_v1` | `20261123T111228Z` | **1/4** | 3/4 | log 2362.01 s; candidate mean 226.67 s/task | complete ZIP SHA-256 `f5bb0edf590003ebaa7064ca2169b18f3c13a041aa9983cd8a2d44267b4db40e` |
| Architecture 2 v2, `phase2_naga_revert_retry_v2` | `20261123T185407Z` | **3/4** | 2/4 | Kaggle 2195.2 s; candidate mean 180.95 s/task | complete ZIP SHA-256 `8ae8f0526276cbc655c685c975a4213107988127f2c8a17de046e8841aaa5e27` |
| Architecture 1 separate evidence-completion run, unchanged candidate | `20261123T194616Z` | **2/4** | 3/4 | log 2222.04 s; candidate mean 216.50 s/task | complete ZIP SHA-256 `bdfeced3222667d9afdd26bc94a71dd45bbad2cb5610cb9bce0ebe0efb47126e` |

These four stochastic smoke runs remain separate records. In particular, the Architecture 1 evidence-completion run is not a replacement for the historical notebook-only run. No Naga architecture has been submitted to the leaderboard.

## Naga Architecture 2 final six-batch `val18` evidence — not a leaderboard submission

| Batch | Run ID | Preserved ZIP SHA-256 |
|---:|---|---|
| 01 | `20261124T101008Z` | `6b546fcf88a01f3e018bcb9a126d106a60af599ef49a3245bf8b29ef3c989e7f` |
| 02 | `20261124T105200Z` | `2fff1f3c66c8ec8dc2fa93971e9812fa18401a197fb37d1c99c9fc3cbe23bb74` |
| 03 | `20261124T113329Z` | `0b5792c7e4b0379ba4faa7c047a28509e3a9f1be11b2e27ce666ebd152e80bd5` |
| 04 | `20261124T122959Z` | `93c64b666cfe92ea53dbaa1edc74515af33d2339e545ec6f83c4a1310a4cc8fe` |
| 05 | `20261125T073829Z` | `9e141591cf49596de0bd85698c0a01b0c2d3b98180adf71d5cecb84b569dee71` |
| 06 | `20261125T082331Z` | `29e9b6a369b629da2a5141f5fc9a9caacaf49efcde471d6ad5cc5a6240241e15` |

Strict aggregate verification: exactly 17 tasks, 34 task-arm sessions, six unique complete batches in the declared global order, and zero infrastructure errors. fast_v3 scored **9/17 (52.9%)**; Revert-and-Retry v2 scored **5/17 (29.4%)**. Paired outcomes were 5 both-pass, 4 reference-only, 0 candidate-only, and 8 neither; exact two-sided p=**0.125**. Genuine failure-triggered retry activations were **0**.

Aggregate artifact hashes:

| Artifact | SHA-256 |
|---|---|
| `aggregate_integrity.json` | `f5e2ea0122563b685a167c617aaa2998cbc5b7a1c4ec3ec6e9c34227c7e80adf` |
| `comparison.csv` | `a7b6bf83c44ea42baeadb12667c2b2ab3aa812e0a8bbfbc30168b5108c11780d` |
| `paired.csv` | `7ff75d3009d734d924b42d081b709107332d4f8de1d2998bee5c58476f4266a3` |
| `summary.csv` | `bcb22fdf8533438740ceb31b294f1a88c03761d89e499a32e6dc9bc5c01e86b1` |
| `summary.json` | `aed8a79041a82d6160fa277058997552a85c4aac9b416f4edf525d16418a5ce1` |

The six raw ZIPs, extracted traces, controls bundles, and aggregate directory are preserved outside Git. Only the source, batch specification, strict aggregator, tests, and compact documentation belong in the proposed PR. Per-agent evaluation notebooks are excluded by team policy.

### Evidence still pending

- Ameya leaderboard screenshot.
- Final selected-agent leaderboard submission, score, ranking, version URL, and screenshot.
