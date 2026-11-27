# final_reproducible_v2

Stronger single-agent package aimed above the matched **0.17** result from v1 / `budgetfit_v9`.

## Architecture choice (evidence-based)
| Approach | Prior LB | Decision |
|---|---|---|
| Budget-Fit + batching (`budgetfit_v9`) | **0.17** | Keep as core |
| Fast loop + alias cookbooks (`fast_v4`) | 0.13 | Merge cookbooks into prompt |
| Pipeline / ensemble / multi-agent | ≤0.13 / 0.10 / 0.08 | Do **not** use |
| LoRA | 0.10 + incomplete weights | Do **not** use |
| Graph-forced retrieval | 0.12 | Optional only after concrete symbol |

## Changes vs final_reproducible_v1 / budgetfit_v9
1. Remove `write_file` (reduce scratch pollution seen on 9/32 val32 tasks for v9).
2. Names-first localization (`def|class` grep before keyword grep).
3. FastAPI alias + may_v1 cookbooks from `fast_v4`.
4. Explicit patch verification loop (≤2 cycles) + unique `/tmp` scratch rule.
5. Sampling `temperature: 0.12` (between v1 `0.08` and Budget-Fit `0.2`).
6. Eval closer to winning band: `timeout_seconds: 240`, `max_turns: 60`, still `8m/28`.

## Model
`gemma-4-31b-it-qat-w4a16-ct` only (competition rule). No second base model.

## Build
```bash
python scripts/build_submission_zip.py --package-dir kaggle_submissions/final_reproducible_v2
```

## Score status
LB score for this exact v2 package: **not run** until you submit. Prior v1 submit scored **0.17**.
