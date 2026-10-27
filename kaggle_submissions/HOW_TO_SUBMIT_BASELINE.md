# How to submit to Kaggle (any teammate)

This competition scores an **agent zip**, not a CSV.  
**Do not commit zips.** Zip a folder locally, upload, then delete the local zip if you want.

## Which folder to use

| Phase | Folder (ready to zip) | Submit by |
|---|---|---|
| **Phase 1** | `kaggle_submissions/phase1_baseline/` | **Nov 1** |
| **Phase 2** | `kaggle_submissions/phase2_prompting_v1/` | **Nov 2** |
| **Phase 2** | `kaggle_submissions/phase2_retrieval_v1/` | **Nov 9** |
| **Phase 2** | `kaggle_submissions/phase2_multagent_v1/` | **Nov 15** |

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
cd kaggle_submissions/phase2_prompting_v1
zip -r ../phase2_prompting_v1.zip . -x '*.gitkeep' -x '.DS_Store' -x 'NOTES.md'
```

**1 submit per day.** After the score appears:

1. Screenshot → `kaggle_submissions/evidence/phase1_baseline.png` (or matching phase2 name)  
2. Log score in README table + `logs/experiments/experiment_log.csv`  
3. Update `GROUP_STATUS.md`

## Do you need `data/raw/`?

- **For zip/upload only:** no — only the agent folder contents matter.  
- **For local work (everyone):** **yes — required.** Download the Kaggle dataset: full is **~20–21 GB**; **skip `snapshots/`** and take the **selective ~880 MB** set into `data/raw/`. See [README §2.4](../README.md#24-competition-data--required-for-every-teammate).

## Editing configs
- **Phase 1:** edit `kaggle_submissions/phase1_baseline/` (or `agent/baseline/` then copy over)  
- **Phase 2:** edit the matching `kaggle_submissions/phase2_*/` folder directly  
- Budget variants: copy from `experiments/budgets/` into that folder’s `eval_config.yaml`  
- LoRA scaffold only: `experiments/lora/` (not ready to submit)
