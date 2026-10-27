# Phase 1 — Competition notes (G.1)

## Task
Autonomous agent navigates a Python repo, reasons about a GitHub-style issue, and produces a patch that passes validation tests (SWE-bench style).

## Inputs / state
- Issue / problem statement (+ optional hints)
- Frozen repo snapshot at `/workspace`
- Optional code graphs + 256-d embeddings
- Offline wheels; no internet in sandbox

## Outputs / actions
- Edits via harness tools (`read_file`, `edit_file`, `write_file`, `run_command`, …)
- Final patch via `submit_patch` (or harness `git diff HEAD`)

## Official metric
Percentage of issues resolved (PASS/FAIL after patch apply + hidden tests).

## Submission format
Zip a folder that has `agent.yaml` at archive root (prompts, configs, optional skills/adapters).  
Team folders: `kaggle_submissions/phase1_baseline/`, `kaggle_submissions/phase2_*` — zip locally before Kaggle upload.

## Constraints
- Allowed models only (Gemma 4 QAT variants); one model per submission
- ~12 hour total compute budget across tasks
- 1 Kaggle submission per day
- Tools limited to harness tools + declared AgentTools
- Public set: 129 tasks (FastAPI, Requests, Rich, HTTPX)

## Baseline plan
Minimal agent (simple prompt + core tools, no LoRA) packaged by Phase 1; Kaggle upload deferred to end of Phase 1 window (by Nov 1).

## Team cheat-sheet
See `technical_details.png` in this folder (task, score, model, zip layout, what wins).
