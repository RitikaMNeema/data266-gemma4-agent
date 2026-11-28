# Prathamesh — how to produce your Kaggle upload

**Important:** This competition does **not** use `submission.csv`.  
You upload **`submission.zip`**: a zip whose **root** contains `agent.yaml`.

## Your three architectures

| # | Folder | Architecture | Best first? |
|---|---|---|---|
| 1 | `phase2_prathamesh_verify_loop_v1/` | Patch verification loop (edit↔test ×3) | Strong candidate |
| 2 | `phase2_prathamesh_static_v1/` | Static analysis gate (`py_compile`+`ast`) | Strong candidate |
| 3 | `phase2_prathamesh_diffguard_v1/` | Sequential coder → diff guard | Try after 1–2 dry-run clean |

All three keep the **Budget-Fit knobs** that scored **0.17** (8 min, 28 calls, think 4096).

## Dry-run (required before zip)

1. Open `notebooks/group4_kaggle_5task_dryrun.ipynb` on Kaggle (GPU).
2. Cell 1: set e.g. `SUBMISSION = 'phase2_prathamesh_verify_loop_v1'`
3. Run. Prefer GATE_PASS / clean patches. Notebook gold-inject does **not** ship in the zip.

## Zip commands (run locally)

```bash
cd /Users/prathameshmankar/Desktop/DATA-266/Project/kaggle_submissions

# pick ONE architecture per day
AGENT=phase2_prathamesh_verify_loop_v1
# AGENT=phase2_prathamesh_static_v1
# AGENT=phase2_prathamesh_diffguard_v1

rm -f ~/Downloads/submission.zip
(
  cd "$AGENT"
  zip -r ~/Downloads/submission.zip . \
    -x '*.DS_Store' -x '*/__pycache__/*' -x '*.ipynb'
)
unzip -l ~/Downloads/submission.zip | head -20   # agent.yaml must be at archive root
```

Upload `~/Downloads/submission.zip` on the competition **Submit Prediction** page.

## After the score
1. Screenshot → `kaggle_submissions/evidence/`
2. Update `GROUP_STATUS.md`, `logs/experiments/experiment_log.csv`, `EVIDENCE_TODO.md`
3. **1 submit per day** — choose the next architecture based on LB + dry-run

## Suggested submit order
1. Day A: `verify_loop_v1` (most distinct vs v9; may convert near-misses)
2. Day B: `static_v1` (cheap safety vs syntax/import deaths)
3. Day C: `diffguard_v1` only if dry-run shows clean SequentialAgent behaviour
