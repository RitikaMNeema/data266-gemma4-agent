# Phase 2.4 — Multi-agent

Rewritten on Oct 29. The coder no longer uses the plan–act–verify prompt that scored 0.06.

- Analyzer is read-only: graph tools and `read_file` only. No shell.
- Coder calls the analyzer once, then does one edit, one targeted test, and `submit_patch`.
- Same 5 min / 28 calls / thinking 512 budget as `phase2_fast_v1`.

**Not the next Kaggle upload.** A nested agent still spends more of the 5 minutes than the single agent. Submit `phase2_fast_v1` first. Upload this folder only after that score is above 0.12.
