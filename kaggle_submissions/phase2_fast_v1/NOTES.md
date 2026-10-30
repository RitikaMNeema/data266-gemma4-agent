# Phase 2 — fast single agent (next Kaggle upload)

Strict pass on Oct 29, after the first draft failed review.

Built from the 0.12 baseline (`phase1_baseline`, ref 57713680). `phase2_prompting_v1` scored 0.06 and is not this folder.

What this zip keeps from the baseline: six tools, 5 minutes, 30 tool calls, 40 turns, no graph tools, no analyzer, no LoRA.

What the strict check changed:

- No fake paths in the prompt. The model must take the symbol and the test name from the issue.
- `old_string` must be copied exactly and must be unique.
- One retry edit is allowed only when the single test still shows the issue failing.
- FastAPI example fixes may land under `docs_src/`.
- The one pytest command is capped at 45 seconds.
- Thinking budget 512 and `max_output_tokens` 4096, so a repeat loop cannot fill the 32k context the way 2048 / 8192 did.

Zip this folder. Do not resubmit `phase2_prompting_v1`.
