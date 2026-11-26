# Evidence Checklist

Screenshots for course grading (G.2 / G.4).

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
| `phase2_budgetfit_v9` | Budget-Fit + batching | **0.17** (ref 58405808; team best) |

### Submissions screenshot

All scored LB submits (proof for table above):

<img src="kaggle_submissions_all_nov4.webp" alt="Kaggle submissions" width="720" />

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
| `phase2_budgetfit_v9` | Budget-Fit + batching | Ritika | Ritika | Nov 16 | **0.17** (ref 58405808) | `ritikamukeshneema/group4-val32-budgetfit-v9` (repository record; exact version URL not recorded here) | **unverified in this checklist** |

**Version:** notebook Save `N` used **before we packaged that agent's zip**. Full link = notebook URL + `/versions/N`.

Day-by-day history → `logs/experiments/experiment_log.csv` · `logs/experiments/performance_over_time.md`

---

## Naga paired smoke evidence — not leaderboard submissions

All four comparisons used `smoke5` with four gold-valid tasks; `fastapi_14186` was excluded after its gold control failed required-test verification. Scores below must not be compared numerically with the official 0.12 baseline or the 0.17 `phase2_budgetfit_v9` leaderboard result.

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

- Exact Kaggle version URL/screenshot for `phase2_budgetfit_v9` in this checklist; its score and ref are recorded in `GROUP_STATUS.md` and `experiment_log.csv`.
- Final selected-agent leaderboard submission, score, ranking, version URL, and screenshot.
