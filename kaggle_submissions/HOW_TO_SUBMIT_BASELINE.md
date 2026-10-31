# How to submit to Kaggle (any teammate)

This competition scores an **agent zip**, not a CSV.  
**Do not commit zips.** Zip a folder locally, rename to `submission.zip` if needed, upload, then delete the local zip if you want.

## Which folder to use

| Phase | Folder (ready to zip) | Status |
|---|---|---|
| **Phase 1** | `kaggle_submissions/phase1_baseline/` | Done — **0.12** |
| **Phase 2** | `kaggle_submissions/phase2_prompting_v1/` | Done — **0.06**. Do not resubmit. |
| **Phase 2** | `kaggle_submissions/phase2_fast_v1/` | Done — **0.12** (tied). Do not resubmit. |
| **Submitted** | `kaggle_submissions/phase2_fast_v2/` | Pending (ref 57823607). **Do not re-upload.** |
| **Hold** | `kaggle_submissions/phase2_retrieval_v1/` | After score > 0.12 |
| **Hold** | `kaggle_submissions/phase2_multagent_v1/` | After score > 0.12 |

Each folder already has `agent.yaml` at its root (required by Kaggle).

## Zip + upload (today: fast_v2)

```bash
git pull
cd kaggle_submissions/phase2_fast_v2
zip -r ../submission.zip . -x '*.gitkeep' -x '.DS_Store' -x 'NOTES.md'
cd ../..

# Website: Submit Predictions → upload submission.zip (name must be submission.zip)
# OR CLI:
python3 -m kaggle competitions submit -c gemma-4-developer-agent \
  -f kaggle_submissions/submission.zip \
  -m "Group4 Phase2 fast_v2 15-call cap"
```

**What this zip is:** same fast single agent as fast_v1, one knob changed — `max_tool_calls` 30→15, prompt says submit by call 12.

**1 submit per day.** After the score appears:

1. Screenshot → `kaggle_submissions/evidence/phase2_fast_v2.png`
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
