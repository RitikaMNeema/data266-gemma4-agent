# Phase 2 — pipeline_think2048 (Ritika, arch 2 knob test)

**Status:** dry run on the 18-task val set pending. Not submitted.

Parent: `phase2_ritika_pipeline_v1` (dry run 5/5, **LB 0.13**, ref 58212197).

## One change
`configs/sampling.yaml`: thinking_budget 512 → **2048** for all three stages. Everything else identical to pipeline_v1.

Why: 512 thinking tokens is small for a 31B model reasoning about unfamiliar code. More thinking per step may give better fixes; it also costs time per step (watch timeouts).

## No task-specific hints
Prompts are byte-identical to pipeline_v1.
