# How to submit to Kaggle (any teammate)

This competition scores an **agent zip**, not a CSV.  
**Do not commit zips.** Zip a folder locally, upload, then delete the local zip if you want.

## Which folder to use

| Phase | Folder (ready to zip) | Upload order | Suggested message |
|---|---|---|---|
| **Phase 1** | `submissions/phase1_baseline/` | 1st — by Nov 1 | `Group4 Phase1 baseline` |
| **Phase 2** | `submissions/phase2_prompting_v1/` | 2nd | `Group4 Phase2 prompting_v1` |
| **Phase 2** | `submissions/phase2_retrieval_v1/` | 3rd | `Group4 Phase2 retrieval_v1` |
| **Phase 2** | `submissions/phase2_multagent_v1/` | 4th | `Group4 Phase2 multagent_v1` |

Each folder already has `agent.yaml` at its root (required by Kaggle).

## Zip + upload (example: Phase 1)

```bash
git pull
cd submissions/phase1_baseline
zip -r ../phase1_baseline.zip . -x '*.gitkeep' -x '.DS_Store' -x 'NOTES.md'
cd ../..

# Website: Submit Predictions → upload submissions/phase1_baseline.zip
# OR CLI:
python3 -m kaggle competitions submit -c gemma-4-developer-agent \
  -f submissions/phase1_baseline.zip \
  -m "Group4 Phase1 baseline"
```

Phase 2 same pattern — change the folder name:

```bash
cd submissions/phase2_prompting_v1
zip -r ../phase2_prompting_v1.zip . -x '*.gitkeep' -x '.DS_Store' -x 'NOTES.md'
```

**1 submit per day.** After the score appears:

1. Screenshot → `submissions/evidence/phase1_baseline.png` (or matching phase2 name)  
2. Log score in README table + `logs/experiments/experiment_log.csv`  
3. Update `GROUP_STATUS.md`

## Do you need `data/raw/`?
**No** — only the folder contents matter.

## Editing configs
- **Phase 1:** edit `submissions/phase1_baseline/` (or `agent/baseline/` then copy over)  
- **Phase 2:** edit the matching `submissions/phase2_*/` folder directly  
- Budget variants: copy from `experiments/budgets/` into that folder’s `eval_config.yaml`  
- LoRA scaffold only: `experiments/lora/` (not ready to submit)
