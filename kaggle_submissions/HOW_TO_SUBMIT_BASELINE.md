# How to submit to Kaggle (any teammate)

This competition scores an **agent zip**, not a CSV.  
**Do not commit zips.** Zip a folder locally, rename to `submission.zip` if needed, upload, then delete the local zip if you want.

## Which folder to use

| Phase | Folder (ready to zip) | Status |
|---|---|---|
| **Phase 1** | `kaggle_submissions/phase1_baseline/` | Done — **0.12** |
| **Phase 2** | `kaggle_submissions/phase2_prompting_v1/` | Done — **0.06**. Do not resubmit. |
| **Phase 2** | `kaggle_submissions/phase2_fast_v1/` | Done — **0.12** (tied). Do not resubmit. |
| **Done** | `kaggle_submissions/phase2_fast_v2/` | **0.08**. Do not resubmit. |
| **Pending** | `kaggle_submissions/phase2_fast_v3/` | Submitted Oct 31 (ref 57859685). 6 min session. Do not re-upload. |
| **Hold** | `kaggle_submissions/phase2_retrieval_v2/` | After dry-run clears 14371 / score > 0.13 |
| **Hold** | `kaggle_submissions/phase2_multagent_v1/` | After score > 0.12 |

Each folder already has `agent.yaml` at its root (required by Kaggle).

## Zip + upload

`phase2_fast_v3` is submitted (ref 57859685, pending). It is the fast_v1 agent with session time 6 minutes. Do not upload it again. Do not upload the 15-call zip (0.08).

**1 submit per day.** After the score appears:

1. Screenshot → `kaggle_submissions/evidence/phase2_fast_v3.png`
2. Log score in README table + `logs/experiments/experiment_log.csv`
3. Update `GROUP_STATUS.md`

## Do you need `data/raw/`?

- **For zip/upload only:** no — only the agent folder contents matter.
- **For local work (team):** **yes — required.** Full Kaggle dataset is **~20–21 GB**; team standard is the **selective ~880 MB** set → `data/raw/` (skip `snapshots/`). See [README §2.4](../README.md#24-competition-data--required-team).

## Editing configs
- **Phase 1:** edit `kaggle_submissions/phase1_baseline/` (or `agent/baseline/` then copy over)
- **Phase 2:** edit the matching `kaggle_submissions/phase2_*/` folder directly
- Budget variants: copy from `experiments/budgets/` into that folder’s `eval_config.yaml`
- LoRA scaffold only: `experiments/lora/` (not ready to submit)
