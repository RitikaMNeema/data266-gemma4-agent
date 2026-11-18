# Member Architectures

Each member must design and build **2–3 distinct agent architectures**.  
For scores → `GROUP_STATUS.md` | For evidence → `kaggle_submissions/evidence/EVIDENCE_TODO.md`

---

## Reference baseline (starting point for everyone — not an architecture)

`phase1_baseline/` — minimal prompt + 6 core tools: `run_command`, `read_file`, `edit_file`, `write_file`, `get_status`, `submit_patch`. No reasoning chain. No budget constraints. All architectures below modify or extend this.

---

## Architectures — tried and open

> **Rule:** Pick an architecture type not yet taken. Add your row at the bottom.

| Architecture type | Variants / folder | What was changed from baseline | Design decision — the core idea | Technical implementation details | Owner |
|---|---|---|---|---|---|
| **Structured CoT prompt** | `phase2_prompting_v1` | Replaced minimal prompt with explicit plan→act→verify chain; increased turns to 60; 28 calls / 5 min | Hypothesis: forcing the model to plan before editing improves bug localization. Each step gated: cannot edit before planning, cannot submit before verifying | Prompt sections localize → reproduce → patch → verify → submit; `max_tool_calls=28`; `max_time_minutes=5`; `max_turns=60`; `thinking=2048` | Sneha |
| **Fast loop — budget tuning** | `phase2_fast_v1` → `phase2_fast_v4` | Removed CoT; tight single-pass loop; time 5→6 min (v3); call budget experiment v2=15 (too tight, 0.08) then back to 30; v4 removed `write_file` | Hypothesis: reasoning overhead wastes budget; a focused agent that edits once and tests once finishes more tasks before timeout. 6 min rescues tasks that die at the 5 min cutoff | Short imperative prompt; `thinking=512`; `max_time_minutes=6`; `max_tool_calls=30` (v2 tried 15); `write_file` removed in v4; alias-aware / may_v1 patch instructions | Sneha |
| **Correctness gate** | `phase2_fast_v5` | Added hard submit gate in prompt: agent cannot call `submit_patch` unless `git diff --name-only \| wc -l` returns ≥ 4; added explicit `field_alias` property code block for Path C; calls 30→32 | Hypothesis: most failures = model submits after editing only 1 file (params.py). Gate forces complete 4-file fix. `field_alias` fix addresses schema test failures that persist even after correct file edits | HARD STOP shell check before submit; `field_alias` + `get_schema_from_model_field` in Path C; `thinking=256`; `max_tool_calls=32`; built on fast_v4 base | **Sneha** (agent/prompt) + **Ritika** (Kaggle dry-run / iterate) |
| **Graph retrieval** | `phase2_retrieval_v2` (**0.12**, ref 58038995) | Re-enabled 3 graph search tools disabled in fast loop; added HARD STOP gate + cookbook A/C/D; think 256 | Hypothesis: model guesses wrong file paths when navigating unfamiliar codebases; graph tools give structural context so model finds the right file on first try. **LB result: no lift vs fast 0.13.** | `get_code_neighbors`, `search_similar_code`, `get_code_subgraph` in `agent.yaml`; HARD STOP gate same as v5; `max_time_minutes=6`; `max_tool_calls=30`; `thinking=256`; cookbook sections A/C/D + `field_alias` | Sneha |
| **Multi-agent pipeline** | `phase2_multagent_v1` | Split into 2 agents: Agent 1 = read-only analyzer; Agent 2 = coder with edit tools | Hypothesis: combining diagnosis and editing in one agent causes hallucinated edits during investigation. Separating roles: analyzer cannot modify files (no shell, no edit, no submit), produces clean diagnosis; coder receives LOCATION + ROOT CAUSE + FIX PLAN then edits | Analyzer tools: `read_file`, `search_similar_code`, `get_code_neighbors`, `get_code_subgraph`; Coder tools: `run_command`, `read_file`, `edit_file`, `get_status`, `submit_patch` (no `write_file`); analyzer called once via `agent_tool`; 6 min / 30 calls / thinking 512. No 4-file HARD STOP (that is fast_v5) | Rajesh |
| **LoRA fine-tuning** | *(open — `experiments/lora/` stub exists)* | Fine-tune model adapter weights on SWE-bench patch data; plug trained adapter into `agent.yaml` | Hypothesis: pre-training the model on successful patches teaches it which files to edit and how to structure diffs — no prompt engineering needed | Adapter-only training (LoRA rank 8–16); safetensors gitignored; training data = resolved SWE-bench instances; plug via model path in `agent.yaml` | **open** |
| **Static analysis pass** | *(open)* | Add lint / type-check tool; agent runs static analysis first, fixes all type errors before submitting patch | Hypothesis: many patch failures = type errors introduced during edit; catching them before submit reduces false passes | Add `pyright` or `mypy` as tool; agent loop: edit → static check → fix errors → submit; build on fast_v4 base | **open** |
| **Patch verification loop** | `phase2_rajesh_verify_loop_v1` | Single agent writes a repro check in `/tmp` from the issue, then loops edit → import check → rerun repro (max 3 rounds) before submit | Hypothesis: one-shot agents submit edits that never fixed the behaviour. Hidden tests are not in-tree, so the agent's own repro script is the stop condition; keeping it in `/tmp` also stops scratch-file pollution | fast_v4 hygiene (no `write_file`, append-only helpers, import check); generic prompt (no public-task cookbooks); locate ≤6 calls; 6 min / 32 calls / thinking 256 | Rajesh |
| **Post-edit critic** | `phase2_rajesh_critic_v1` | Coder edits first, then calls a read-only `patch_reviewer_agent` once via `agent_tool`; reviewer returns `VERDICT: APPROVE` or ≤3 FIX items | Hypothesis: an independent reviewer that sees only issue + diff catches missed call sites, wrong exception text, broken imports and scratch files better than self-review. Differs from multagent_v1 (analyzer *before* edit) and Ritika pipeline_v1 (fixed stages; reviewer edits + submits) | Reviewer tools `run_command`, `read_file` (≤5 calls): `git diff`, `py_compile` + import, `git grep` other call sites. Coder passes `ISSUE:` verbatim (agent_tool sub-agents do not see the conversation). Coder skips review after call 22. 6 min / 30 calls / thinking 256 | Rajesh |
| *(your architecture)* | *(your folder)* | | | | |

---

## How to add your architecture

1. Pick an **open** row above — or propose a new type not listed
2. Create folder: `kaggle_submissions/phase2_<yourname>_v1/`
3. Copy nearest existing agent as base (e.g. `phase2_fast_v4/`)
4. Make your design change — document **what** and **why** in `NOTES.md` inside your folder
5. Replace the open row (or add a new row) in the table above with your details
6. Run dry-run → submit → record score in `GROUP_STATUS.md`
