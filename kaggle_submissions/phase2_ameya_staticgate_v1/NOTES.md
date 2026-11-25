# phase2_ameya_staticgate_v1 (Ameya architecture 2 — Static-analysis gate)

**Architecture type:** Static-analysis gate (distinct from Ritika Budget-Fit and Rajesh verify-loop).

## What / why
After every edit, require `py_compile` (+ import when possible) before further exploration or `submit_patch`. Hypothesis: many failures are broken syntax/imports; a hard static gate reduces invalid patches.

## Base knobs
Model `gemma-4-31b-it-qat-w4a16-ct`; 8 min / 28 calls / 80 turns / 240s; think 4096.

## Result
- Local package/zip validation: run at submit time
- Kaggle LB: **not submitted yet** — blocked 2026-11-25 by team pending submit ref 58849093 (Rajesh). Zip built & validated; submit next when slot free.
- Dry-run: not run

## Dry-run
`SUBMISSION = 'phase2_ameya_staticgate_v1'`
