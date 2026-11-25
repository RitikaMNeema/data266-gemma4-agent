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
| **Graph retrieval** | `phase2_retrieval_v2` (**0.12**, ref 58038995) | Re-enabled 3 graph search tools disabled in fast loop; added HARD STOP gate + cookbook A/C/D; think 256 | Hypothesis: model guesses wrong file paths when navigating unfamiliar codebases; graph tools give structural context so model finds the right file on first try. **LB result: no lift vs fast 0.13.** | `get_code_neighbors`, `search_similar_code`, `get_code_subgraph` in `agent.yaml`; HARD STOP gate same as v5; `max_time_minutes=6`; `max_tool_calls=30`; `thinking=256`; cookbook sections A/C/D + `field_alias` | Sneha |
| **Multi-agent pipeline** | `phase2_multagent_v1` (**0.08**) | Designed as analyzer + coder; **LB zip ships single coder** (analyzer removed). Prompt = fast_v4 alias/may_v1 checklists | Hypothesis (design): role split reduces hallucinated edits. **LB result: 0.08 — no lift vs fast 0.13.** | Zip: `agent.yaml` + prompts/configs/eval at root; think 512 / out 8192; 6 min / 30 calls. Owner Rajesh; submitted by Sneha. | Rajesh |
| **LoRA / PEFT adapter** | `phase2_lora_v1` (**0.10**, refs 58114338 timeout → 58147267) | Fast-loop agent + traj short LoRA `main_lora` (r=16) on competition QAT 31B; eval tightened 7m/40 → **5m/30** after timeout | Hypothesis: SFT on harness trajectories teaches tool/format habits the base model lacks. **LB result: 0.10 — no lift vs fast 0.13.** Dry-run GATE_PASS needed notebook gold inject (does not ship). | `adapter: main_lora`; PEFT weights gitignored (~405 MB); `max_time_minutes=5.0`; `max_tool_calls=30`; see `HOW_TO_SUBMIT_LORA.md` + `experiments/lora/RESEARCH.md` | Sneha |
| **Budget-Fit single agent** | `phase2_budgetfit_v1` (**0.13**); `phase2_budgetfit_v2` (**0.12**) | Public Budget-Fit knobs. Thinking 4096, 8 min / 28 calls. v2 = prompt-only (edit recovery / verify cap). | v1 tied fast 0.13 (no lift vs public ~0.17 draws). v2 prompt delta no lift (0.12). | Graph tools listed but prompt-banned. `include_thoughts: true`. Source: Wilmer via SebAustin `v5_budgetfit` | Sneha |
| **Names-first single agent** (Ritika arch 1) | `phase2_ritika_names_first_v1` (**0.12**); variants `names_first_v2`, `all_sites_v1` (not submitted); `names_first_big` (val18 6/17) | fast_v3 + names-first search order; graph tools for neighbours only | Hypothesis: issues name the code to change; grepping `def/class NAME` finds the file faster than keywords or embeddings (offline: names top-1 42% vs grep 32%, embeddings 27%). **LB 0.12 — no lift.** | One `LlmAgent`; step 2 `git grep -n -E "(def\|class) NAME\b"`; 6 min / 30 calls; think 512 | Ritika |
| **Sequential pipeline** (Ritika arch 2) | `phase2_ritika_pipeline_v1` (**0.13**); `pipeline_budget45` (**0.13**); `pipeline_v2` (**0.01**); `think2048`, `v2_big`, `v3` (not submitted) | Three `LlmAgent`s in a fixed order: read-only locator → fixer (no submit) → reviewer (diff check, cleanup, submit) | Hypothesis: separate roles with separate tools stop the agent skipping steps and catch scratch files before submit. **LB 0.13 — tied fast.** v2's reproduce-first step broke on the LB (0.01). | `agent_class: SequentialAgent`; `sub_agents` via `config_path`; state passed with `output_key` → `{location?}`, `{fix_summary?}`; per-stage call caps in prompts | Ritika |
| **Parallel localization ensemble** (Ritika arch 3) | `phase2_ritika_ensemble_v1` (**0.10**); `ensemble_v2` (dry-run 2/5, not submitted) | Three read-only locators run in parallel (names, grep, graph) and each report; one fixer picks the file by agreement | Hypothesis: each search method finds files the others miss, so voting beats any one. **LB 0.10 — no lift**; ParallelAgent crashed on 1/5 dry-run tasks. | `SequentialAgent[ParallelAgent(3 × LlmAgent, output_key each), fixer]`; ≤4 calls per locator | Ritika |
| **Budget-Fit + batching** (Ritika) | `phase2_budgetfit_v9` (**0.17**); `phase2_budgetfit_v10` (**0.17**, prompt rewrite); `phase2_budgetfit_v11` (**0.15**) | budgetfit_v2 + one prompt rule: chain related shell steps in one `run_command`, verify an edit in the same call | Hypothesis: with 28 calls, each call should do more work. val32 16/32 (v2 15/32). **LB 0.17.** | Prompt-only change; same 8 min / 28 calls / think 4096 as Budget-Fit | Ritika |
| **Static analysis pass** | *(open)* | Add lint / type-check tool; agent runs static analysis first, fixes all type errors before submitting patch | Hypothesis: many patch failures = type errors introduced during edit; catching them before submit reduces false passes | Add `pyright` or `mypy` as tool; agent loop: edit → static check → fix errors → submit; build on fast_v4 base | **open** |
| **Patch verification loop** (Rajesh arch 2) | `phase2_rajesh_verify_loop_v1` (val18 **8/17**, ties v9; LB pending ref 58849093) | budgetfit_v9 + one prompt change: reproduce the issue with an **inline** check (`python3 - <<'PY'`, no file), then loop edit → `py_compile` + recheck, max 3 rounds | Hypothesis: the largest val18 failure group is right file, wrong/incomplete fix (7/17); an issue-derived check as the stop condition catches it. Inline check avoids pipeline_v2's shared `/tmp/repro.py` LB failure (0.01) | v9 tools, budget (8 min / 28 calls / 80 turns) and sampling (think 4096) unchanged; v9's ≤2 verify calls replaced by ≤3 edit→check rounds | Rajesh |
| **Post-edit critic** (Rajesh arch 3) | `phase2_rajesh_critic_v1` (val18 **6/17**, 7 polluted; not submitted) | budgetfit_v9 coder + read-only `patch_reviewer_agent` via `agent_tool`, called once after the edit; returns `VERDICT: APPROVE` or ≤3 FIX items | Hypothesis: an independent reviewer that sees only issue + diff catches incomplete multi-file fixes and spec mismatches better than self-review. Differs from multagent_v1 (analyzer *before* edit) and pipeline_v1 (fixed stage that edits + submits) | Reviewer: `run_command`, `read_file`, ≤3 calls, think 1024, writes no files; checks diff, `py_compile` + import, `git grep` other call sites. Reviewer reads the issue from session state (`{problem_description?}`), since agent_tool sub-agents see no history; skips review after call 20 / ~6 min | Rajesh |
| **Ameya Budget-Fit precursor** | `phase2_ameya_budgetfit_v1` (**0.17**, ref 58487702) | Early Budget-Fit package before primary arch selection | History only — superseded by arch 1 = v3 @ 0.18 | — | Ameya |
| **Ameya Budget-Fit cookbooks (failed)** | `phase2_ameya_budgetfit_v2` (**0.15**, ref 58536963) | Heavier prompt / no write_file | Measured no-lift; not a primary arch | do not resubmit | Ameya |
| **Ameya Budget-Fit single agent** (Ameya arch **1** — primary) | `phase2_ameya_budgetfit_v3` (**0.18**, ref 58757014) | Short Budget-Fit v10-style prompt after cookbooks miss | **First / primary Ameya architecture.** **LB 0.18.** | 8m/28/80 turns; temp 0.2; think 4096 | Ameya |
| **Ameya static-analysis gate** (Ameya arch **2**) | `phase2_ameya_staticgate_v1` (not submitted) | Require `py_compile`/import after every edit before submit | Hypothesis: catch broken patches before grading. Distinct from Ritika Budget-Fit and Rajesh issue-reproduce verify-loop. | Same 8m/28/think4096 model; gate is the architecture | Ameya |
| **Ameya surgical minimal-diff** (Ameya arch **3**) | `phase2_ameya_surgical_v1` (not submitted) | No `write_file`; tiny edit_file patches + diff-stat self-check | Hypothesis: small diffs reduce pollution/regressions. Distinct from Ritika Budget-Fit and Rajesh critic. | Same budget/model; no write_file | Ameya |
| *(your architecture)* | *(your folder)* | | | | |

---

## How to add your architecture

1. Pick an **open** row above — or propose a new type not listed
2. Create folder: `kaggle_submissions/phase2_<yourname>_v1/`
3. Copy nearest existing agent as base (e.g. `phase2_fast_v4/`)
4. Make your design change — document **what** and **why** in `NOTES.md` inside your folder
5. Replace the open row (or add a new row) in the table above with your details
6. Run dry-run → submit → record score in `GROUP_STATUS.md`
