# Phase 2 — retrieval_v2 (LB zip v1)

**Status:** first submit 2026-11-05 (ref **58015858**) — **Notebook Threw Exception**, no public score. Minimal zip ready in `Downloads/submission.zip` for retry after daily reset.

## In this zip
`agent.yaml` + graph tools, `prompts/system.md` (Path A–D + HARD STOP ≥4 files + `field_alias`), `eval_config.yaml` (**6 min / 30**), `configs/sampling.yaml` (think **256**). Retry zip omits NOTES + wheels.

## Levers vs fast_v4 (0.13)
- Graph tools re-enabled (≤1 call; Path cookbooks first)
- HARD STOP + `field_alias` schema title

## Dry-run history
Notebook `gemma-notebook` v39–45; best ~4/5 (14371 params-only). Soft-fixed graph budget before zip.
