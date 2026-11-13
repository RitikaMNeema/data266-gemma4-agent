# How to submit to Kaggle (any teammate)

This competition scores an **agent zip**, not a CSV.  
**Do not commit zips.** Zip a folder locally, rename to **`submission.zip`**, upload, then delete the local zip if you want.

## Which folder to use

| Phase | Architecture | Folder (ready to zip) | Status | Notebook |
|---|---|---|---|---|
| **Phase 1** | Baseline | `kaggle_submissions/phase1_baseline/` | Done — **0.12**. Do not resubmit. | [v4](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/4) |
| **Phase 2** | Structured CoT | `kaggle_submissions/phase2_prompting_v1/` | Done — **0.06**. Do not resubmit. | [v6](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/6) |
| **Phase 2** | Fast loop | `kaggle_submissions/phase2_fast_v1/` | Done — **0.12**. Do not resubmit. | [v11](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/11) |
| **Phase 2** | Fast loop | `kaggle_submissions/phase2_fast_v2/` | Done — **0.08**. Do not resubmit. | [v18](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/18) |
| **Phase 2** | Fast loop | `kaggle_submissions/phase2_fast_v3/` | Done — **0.13**. Do not resubmit. | [v25](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/25) |
| **Phase 2** | Fast loop | `kaggle_submissions/phase2_fast_v4/` | Done — **0.13**. Do not resubmit. | [v35](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/35) |
| **Phase 2** | Graph retrieval | `kaggle_submissions/phase2_retrieval_v2/` | Done — **0.12** (ref 58038995). Do not resubmit. | [v45](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/45) |
| **Phase 2** | Multi-agent | `kaggle_submissions/phase2_multagent_v1/` | Done — **0.08**. Do not resubmit. | [v62](https://www.kaggle.com/code/snehasjsu/gemma-notebook/versions/62) |
| **Phase 2** | LoRA | `kaggle_submissions/phase2_lora_v1/` | Done — **0.10** (ref 58147267). Do not resubmit. Large zip → [`HOW_TO_SUBMIT_LORA.md`](HOW_TO_SUBMIT_LORA.md). | [v23](https://www.kaggle.com/code/snehasjsu/group4-lora-ab/versions/23) |
| **Phase 2** | Budget-Fit | `kaggle_submissions/phase2_budgetfit_v1/` | Ready. Not submitted. Zip is `~/Downloads/submission.zip`. | [gemma-notebook](https://www.kaggle.com/code/snehasjsu/gemma-notebook) |

Each folder already has `agent.yaml` at its root (required by Kaggle).

## Dry-run before you zip (notebook rule)

1. Use **only** [`../notebooks/group4_kaggle_5task_dryrun.ipynb`](../notebooks/group4_kaggle_5task_dryrun.ipynb)  
2. Set Cell 1: `SUBMISSION = 'phase2_<your_folder>'`  
3. Run on Kaggle (GPU) → if gate passes, zip **that folder** (not a new `.ipynb`)  
4. **Do not** commit a separate per-agent notebook to this repo  
5. **Dry-run ≠ LB** — notebook AUTO-APPLY / gold inject does **not** ship in the zip

Details: [`README.md` in this folder](README.md#notebooks-team-rule--read-before-you-push) · [root README §2.3](../README.md#23-notebooks)

## Zip + upload

**1 submit per day.** After the score appears, same day:

1. Screenshot → `kaggle_submissions/evidence/` (or refresh `kaggle_submissions_all_nov4.webp`)
2. Update `kaggle_submissions/evidence/EVIDENCE_TODO.md`
3. Log score in README §0.1 + `logs/experiments/experiment_log.csv`
4. Update `GROUP_STATUS.md`

## Do you need `data/raw/`?

Only for local exploration. Kaggle scoring does not use your laptop `data/raw/`. Team download standard: selective ~880 MB (skip `snapshots/`). See [README §2.4](../README.md#24-competition-data--required-team).
