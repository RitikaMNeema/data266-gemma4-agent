# Phase 2 — fast single agent (next Kaggle upload)

Built after `phase2_prompting_v1` scored **0.06** (ref 57749125) against the Phase 1 baseline **0.12** (ref 57713680).

What changed versus the 0.12 baseline, in one direction: finish fast and run one existing test.

- Short workflow: issue → one search → one read → one edit → one targeted pytest → `submit_patch`
- Reading `tests/` is allowed. Editing tests is not.
- Same failing call stops after two tries.
- `thinking_budget: 512`, `max_output_tokens: 4096`, 5 min / 28 calls / 40 turns
- No graph tools, no analyzer, no LoRA

Zip this folder. Do not resubmit `phase2_prompting_v1`. Hold retrieval and multi-agent until this score is above 0.12.
