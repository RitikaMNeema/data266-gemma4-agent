# Phase 1 — Kaggle submit deferred

Team decision: do **not** submit to Kaggle yet. Keep the baseline local.

- Artifact ready: `submissions/dist/submission.zip`
- This competition does **not** use a prediction CSV; the scored file is the agent zip.
- Submit later (target: before Nov 1) for the official baseline score (G.2 / G.6 reference).

When submitting later:
```bash
cd ~/Desktop/data266-gemma4-agent
python3 -m kaggle competitions submit -c gemma-4-developer-agent \
  -f submissions/dist/submission.zip \
  -m "Group4 Phase1 baseline: minimal prompt+tools, no LoRA"
```
Then save screenshot to `submissions/evidence/` and log the score.
