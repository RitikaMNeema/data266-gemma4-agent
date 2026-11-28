# Phase 3 — Merge decision (Nov 22, updated Nov 27 with all members' results)

**Merged agent:** `agent/merged/`, byte-identical to `kaggle_submissions/phase2_budgetfit_v10/` (single `LlmAgent`, Budget-Fit budget, v10 prompt).

## Candidates and evidence

| Candidate | LB | Local (32-task val) | Decision |
|---|---|---|---|
| **budgetfit_v10** | **0.17**, rerun 0.13 | **16/32**, 1 empty, 254 s | **Merged** |
| ameya_budgetfit_v3 (team B) | **0.18** | — | **Same files as v10** (only the agent name differs): a fourth v10 draw. v10's LB draws: 0.17, 0.13, 0.18 |
| budgetfit_v9 | **0.17**, rerun 0.15 | 16/32, 1 empty, 244 s | Equal evidence; v10's prompt is shorter and states one budget plan, so v10 is the base |
| ameya_budgetfit_v1 / v2 (team B) | 0.17 / 0.15 | — | v1 is another Budget-Fit draw; v2 (longer prompt, cookbooks, no `write_file`) lower. Rejected |
| budgetfit_v13 (v10 + call-site sweep + compare-with-issue + unique scratch names) | — | 14/32, **5 empty**, 279 s | Rejected (failed gate ≥17/32, ≤1 empty) |
| budgetfit_v11 (v10 + 4 localization rules) | 0.15 | 15/32, 5 empty | Rejected |
| budgetfit_v12 (v10 + broken-call recovery) | 0.15 | 15/32, 4 empty | Rejected |
| v10 with 32 calls / temperature 0 | — | 15/32 / 15/32 | Rejected (noise) |
| pipeline_v1 (Ritika arch 2) | 0.13 | val18 7/17 (v10-family 8/17 on the same tasks) | Rejected |
| names_first_v1 / ensemble_v1 (Ritika arch 1 / 3) | 0.12 / 0.10 | — | Rejected |
| fast_v3 / v4, retrieval_v2, multagent_v1, lora_v1 | 0.13 / 0.13 / 0.12 / 0.08 / 0.10 | — | Rejected |
| rajesh_verify_loop_v1 (team B) | 0.15 | val18 8/17 (v10-family 8/17), 0 scratch files | Ties v10 locally, lower on LB. Rejected |
| rajesh_critic_v1 | — | val18 6/17, 7 scratch-file patches | Rejected |
| naga_selfcheck_v1 (Haritha, team A) | 0.13 | smoke 3/4 vs 2/4, then 2/4 vs 3/4 | Rejected |
| naga_revert_retry_v2 (Haritha) | — | val18 5/17 vs fast_v3 9/17 (p = 0.125), 0 retries triggered | Rejected |
| prathamesh_verify_loop / static / diffguard, tejas_verify_loop | — | no dry-run or LB result recorded | On `main` since Nov 26; no evidence to choose them on |
| tejas_loop_refiner_v1 (PR #24, LoopAgent) | — | not run | Not merged; no evidence |

## Update Nov 27: nothing replaces v10
Since Nov 22 every member's architecture has reached `main` (Prathamesh #23, Tejas #25, Haritha #21, Rajesh, Ameya). The new LB results are 0.15 (Rajesh verify loop), 0.13 (Naga Self-Check), and 0.17 / 0.15 / 0.18 (Ameya v1–v3). The only score above 0.17 (Ameya v3, 0.18) uses **v10's files unchanged**. Every architecture that changed v10's behaviour — a verify loop, a critic, a self-check, revert-and-retry, extra localization rules — scored the same or lower, locally and on the LB. `agent/merged/` stays v10.

**Group 4 public best: 0.18** (team B), **team A: 0.17**. Baseline 0.12 → +0.06.

## What the merged agent contains, and where each piece came from
| Piece | Origin |
|---|---|
| Single agent, 8 min / 28 calls / 80 turns / 240 s commands, thinking 4096, output 8192 | Public Budget-Fit agent (verracodeguacas, Apache 2.0), brought in by Sneha (`budgetfit_v1`) |
| "Hidden tests are written from the issue: use its names and messages literally"; edit by call 12; no graph tools | Budget-Fit prompt (Sneha v1/v2) |
| Edit recovery (re-read and retry with a smaller `old_string`) | Sneha (`budgetfit_v2`) |
| Batch shell steps into one `run_command` | Ritika (`budgetfit_v9`) |
| One consistent budget plan; title-only issue search; no backslash heredocs; source-only grep; `patch_size > 0` check | Ritika (`budgetfit_v10`) |
| Search source before keywords (`def`/`class` names) | Ritika (names_first study, carried into v10's "Find the code") |
| Scratch files in `/tmp` only | All teams' lesson; Ritika's `pipeline_v2` (0.01) showed the cost |

## Why nothing more was merged
The error analysis (`error_analysis.md`) shows every v10-family configuration passes the same 12 tasks, fails the same 15, and differs only on 5 flaky tasks. Three attempts to add steps (v11, v12, v13) each **lowered** the local score, and all three raised empty patches: any extra instruction, even one placed after the edit, delays the first edit. The safest merge is the unchanged v10.

## Final Kaggle selection (Phase 4)
Select **v10** and **v9** (both 0.17) as the two final submissions unless a later candidate beats 16/32 locally *and* scores ≥0.17 on the LB.
