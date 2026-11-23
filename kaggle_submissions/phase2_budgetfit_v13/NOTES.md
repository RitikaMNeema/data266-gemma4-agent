# Phase 3 — budgetfit_v13 (Ritika): merge candidate 1

**Status:** val32 dry run running (`ritikamukeshneema/group4-val32-budgetfit-v13`). Not submitted.

Parent: `phase2_budgetfit_v10` (LB 0.17, rerun 0.13; val32 16/32). `agent.yaml`, `eval_config.yaml` and `configs/sampling.yaml` are byte-identical to v10. Prompt changes only, all **after the first edit**: v11 showed that anything added before the first edit raises empty patches.

## Why (from `logs/experiments/error_analysis.md`)
v10's 16 val32 failures: 6 missed files in multi-file fixes, 6 wrong fixes in the right file, 3 wrong file, 1 empty. Across 4 runs, 12 tasks always pass, 15 never pass, and 5 are flaky; all score differences come from those 5, whose failures are wrong fixes.

## Changes
1. **Call-site sweep:** one `git grep` for the changed name right after the first edit, then update other definitions, sync/async twins, compat copies and call sites. Targets the small multi-file tasks (2–4 files).
2. **Compare with the issue:** check with the targeted test or the issue's own example (`python -c`), and compare the output with what the issue says should happen. At most one correction. Targets wrong fixes in the right file, including the flaky tasks.
3. **Unique scratch names:** prefer `python -c`; any file goes in `/tmp` with a unique name. Avoids the shared-file failure that sank `pipeline_v2` (LB 0.01).

## Gate
Submit only if val32 ≥ 17/32 with no more empty patches than v10 (1) and mean time ≤ ~270 s. A single run moves by ±1 task, so 16/32 is a tie.
