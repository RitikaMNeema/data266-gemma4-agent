# How to submit the Phase 1 baseline to Kaggle

**Anyone on the team can do this.** You do **not** train a model or upload a CSV.  
This competition scores an **agent zip**, not predictions.

## What to upload

```text
submissions/dist/submission.zip
```

Already contains: `agent.yaml` (root), `prompts/`, `configs/`, `eval_config.yaml`.

## Steps

### Website
1. https://www.kaggle.com/competitions/gemma-4-developer-agent  
2. Accept Rules if prompted  
3. Submit → upload `submissions/dist/submission.zip`  
4. Wait for score → screenshot → `submissions/evidence/phase1_baseline.png`  
5. Log score in `logs/experiments/experiment_log.csv`  
6. Update `submissions/evidence/submission_calendar.md` and `GROUP_STATUS.md`

### CLI
```bash
git pull
python3 -m kaggle competitions submit -c gemma-4-developer-agent \
  -f submissions/dist/submission.zip \
  -m "Group4 Phase1 baseline: minimal prompt+tools, no LoRA"
```

## Do you need data/raw for this submit?
**No.** Rebuild zip only if `agent/baseline/` changed.
