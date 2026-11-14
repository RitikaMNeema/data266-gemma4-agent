# Phase 2 — budgetfit_v2 (tomorrow slot)

Same Budget-Fit **model / eval / sampling** as `phase2_budgetfit_v1`. **Prompt-only** delta for the second final-seat attempt (~0.17 band).

## When to upload

1. Wait for `budgetfit_v1` LB score.
2. Next UTC day: upload this zip (one daily slot).
3. Goal: second high score for Kaggle’s **2 final picks**.

## What changed vs v1

| Keep identical | Prompt-only adds |
|---|---|
| 8 min / 28 calls / 80 turns / timeout 240 | Issue text = literal hidden-test spec |
| think 4096, thoughts on, temp 0.2 | `edit_file` recovery after 2 fails (heredoc replace) |
| Same 9 tools; graph tools still banned in prompt | Verify ≤ 2 calls |
| Same model `gemma-4-31b-it-qat-w4a16-ct` | Always `git diff` then `submit_patch` |

Do **not** change yaml knobs for this experiment — one variable only (prompt).

## Zip contents

`agent.yaml`, `eval_config.yaml`, `configs/sampling.yaml`, `prompts/system.md`.  
`NOTES.md` stays out of the zip.

## Submit

```bash
cd kaggle_submissions/phase2_budgetfit_v2
zip -r ~/Downloads/submission.zip agent.yaml eval_config.yaml configs prompts
```

Direct upload on the competition page.
