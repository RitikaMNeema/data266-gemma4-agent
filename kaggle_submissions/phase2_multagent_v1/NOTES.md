# Phase 2.4 — Multi-agent

Rewritten on Oct 29. The coder no longer uses the plan–act–verify prompt that scored 0.06.

- Analyzer is read-only: graph tools and `read_file` only. No shell.
- Coder calls the analyzer once, then does one edit, one targeted test, and `submit_patch`.
- Same 5 min / 28 calls / thinking 512 budget as `phase2_fast_v1`.

**Not the next Kaggle upload.** fast_v1 scored 0.12 (tied). Today’s zip is `phase2_fast_v2`. Upload this folder only if a score rises above 0.12.
