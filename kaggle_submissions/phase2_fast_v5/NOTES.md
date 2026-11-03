# Phase 2 — fast_v5 (today’s upgrade candidate)

## Why (vs v4 = 0.13)
v4 ≈ v3 budget (6m/30) + small prompt. LB tied **0.13**.
v5 zip-visible levers:
1. **Hard Path C gate** — mandatory 4-file alias checklist before `submit_patch` (fixes repeated `14371` params-only)
2. **thinking_budget 256** (more tool calls in-session; dry-run evidence)
3. Path A / may_v1 cookbooks from retrieval dry-runs (no graph tools)
4. Scratch ban (`/tmp` only)

## LB zip contents (what Kaggle gets)
`agent.yaml`, `prompts/system.md`, `eval_config.yaml` (**6.0** min), `configs/sampling.yaml` (think **256**).
**Not** in zip: notebook inject, formfeed override, 8-min dry-run override.

## Upload gate (dry-run first)
Notebook: `notebooks/group4_kaggle_5task_dryrun_fast_v5.ipynb`
- gold OK
- **≥4/5 PASS**, **5/5 clean**
- **`fastapi_14371` must be real PASS** (all 4 alias files in patch)
- `14186` may be `PASS_formfeed_override` in notebook only

If `14371` fails → **do not upload** today.
