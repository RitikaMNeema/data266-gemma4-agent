# Phase 2.1 — Prompting experiment

**Hypothesis:** A stricter plan–act–verify prompt (localize → reproduce → minimal edit → short verify → submit), with hard anti-patterns (no test edits, no full pytest, short outputs), raises resolve rate vs Phase 1 baseline without adding graph tools or LoRA yet.

**Change vs Phase 1:** `prompts/system.md` only (+ light eval tweak to 28 tool calls). Same model, same 6 core tools.

**Compare on:** same `data/splits/local_split.json` when local harness exists; else Kaggle score vs baseline.

**Submit folder:** `submissions/phase2_prompting_v1/` (sync from this experiment; zip locally for Kaggle).
