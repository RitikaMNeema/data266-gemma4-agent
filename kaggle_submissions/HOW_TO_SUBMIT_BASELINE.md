# How to submit to Kaggle (any teammate)

This competition scores an **agent zip**, not a CSV.  
**Do not commit zips.** Zip a folder locally, upload, then delete the local zip if you want.

## Which folder to use

| Phase | Folder (ready to zip) | Submit by |
|---|---|---|
| **Phase 1** | `kaggle_submissions/phase1_baseline/` | Done — 0.12 |
| **Phase 2** | `kaggle_submissions/phase2_prompting_v1/` | Done — 0.06. Do not resubmit. |
| **Next** | `kaggle_submissions/phase2_fast_v1/` | Upload this zip |
| **Hold** | `kaggle_submissions/phase2_retrieval_v1/` | After fast_v1 beats 0.12 |
| **Hold** | `kaggle_submissions/phase2_multagent_v1/` | After retrieval, only if that score beats fast_v1 |

Each folder already has `agent.yaml` at its root (required by Kaggle).

## Zip + upload (example: Phase 1)

```bash
git pull
cd kaggle_submissions/phase1_baseline
zip -r ../phase1_baseline.zip . -x '*.gitkeep' -x '.DS_Store' -x 'NOTES.md'
cd ../..

# Website: Submit Predictions → upload kaggle_submissions/phase1_baseline.zip
# OR CLI:
python3 -m kaggle competitions submit -c gemma-4-developer-agent \
  -f kaggle_submissions/phase1_baseline.zip \
  -m "Group4 Phase1 baseline"
```

Phase 2 same pattern — change the folder name:

```bash
cd kaggle_submissions/phase2_fast_v1
zip -r ../phase2_fast_v1.zip . -x '*.gitkeep' -x '.DS_Store' -x 'NOTES.md'
cd ../..
python3 -m kaggle competitions submit -c gemma-4-developer-agent \
  -f kaggle_submissions/phase2_fast_v1.zip \
  -m "Group4 Phase2 fast_v1 one targeted test"
```

**1 submit per day.** After the score appears:

1. Screenshot → `kaggle_submissions/evidence/phase1_baseline.png` (or matching phase2 name)  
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
