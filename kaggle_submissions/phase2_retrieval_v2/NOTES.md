# Phase 2 — retrieval_v2 (LB zip v1)

**Status:** ready to zip — first LB submit (never scored). Dry-run best ~4/5 (notebook v39–45); fail mode was 14371 params-only.

## In this zip
`agent.yaml` + graph tools, `prompts/system.md` (Path A–D + HARD STOP ≥4 files + `field_alias`), `eval_config.yaml` (**6 min / 30**), `configs/sampling.yaml` (think **256**).

## Levers vs fast_v4 (0.13)
- Graph tools re-enabled (use ≤1 call; Path cookbooks first)
- HARD STOP + `field_alias` schema title (same gate idea as fast_v5)

## Do not
Re-upload scored fast_v3/v4. Notebook dry-run ≠ LB.
