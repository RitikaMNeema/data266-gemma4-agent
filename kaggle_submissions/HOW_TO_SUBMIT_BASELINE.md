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
| **Removed** | `phase2_fast_v3` | Temperature 0 copy of fast_v1. Never submitted. Do not recreate for upload. |
| **Next** | `kaggle_submissions/phase2_fast_v4/` | **Upload this** — fast_v1 with session time 6 minutes |
| **Hold** | `kaggle_submissions/phase2_retrieval_v1/` | After score > 0.12 |
| **Hold** | `kaggle_submissions/phase2_multagent_v1/` | After score > 0.12 |

Each folder already has `agent.yaml` at its root (required by Kaggle).

## Zip + upload (today: fast_v4)

```bash
cd kaggle_submissions/phase2_fast_v4
zip -r ../submission.zip . -x '*.gitkeep' -x '.DS_Store' -x 'NOTES.md'
```

Upload file name must be **`submission.zip`**. Message: `Group4 Phase2 fast_v4 6 min`.

**What this zip is:** the 0.12 fast_v1 agent with one change — session time 5 minutes → 6. Prompt, 30 calls, and temperature 0.2 stay the same. Do not upload the 15-call zip (0.08).

**1 submit per day.** After the score appears:

1. Screenshot → `kaggle_submissions/evidence/phase2_fast_v4.png`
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
