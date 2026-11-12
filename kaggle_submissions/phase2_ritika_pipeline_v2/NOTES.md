# Phase 2 — pipeline_v2 (Ritika, architecture 2, version 2)

**Status:** val18 **8/17**, 1 empty, 2 timeouts (`logs/experiments/val18_task_set.md`). Scheduled for the Nov 13 LB slot (best val18 profile; the larger-budget variants scored 7/17 and 6/17).

Parent: `phase2_ritika_pipeline_v1` (**LB 0.13**, val18 7/17). Same structure (SequentialAgent: locator → fixer → reviewer), same tools, sampling and time/call budget (6 min / 30 calls).

## Why
On val18, pipeline_v1 touched a correct file in 13 of 17 tasks, but 7 failures were a wrong or partial fix in the right file (`logs/experiments/val18_task_set.md`). Finding the file is no longer the main problem; checking the fix is. More thinking (think2048) did not help: it ran out of time.

## Changes
1. **Fixer reproduces first.** It writes `/tmp/repro.py` (≤25 lines, from the issue's example, ending in an `assert` of the expected behaviour), runs it before editing, then re-runs after. If it still fails, the output points to the next place to edit (at most 2 rounds). This targets wrong fixes and missed second sites in multi-file bugs.
2. **Scripts only in `/tmp`.** Scratch files in `/workspace` (`reproduce_issue.py`) appeared in v1 and think2048 patches.
3. **Reviewer re-runs the repro** when the fixer reports it still failing or the reviewer corrects the diff; otherwise one named test as before.
4. Stage caps 7 / 15 / 6 (were 8 / 12 / 8): calls move to the fixer.
5. `max_turns` 40 → 60: v1 hit the turn cap before any edit on `fastapi_14372`.

## Risk
Reproduction costs 2–3 calls and some time. If it raises timeouts or empty patches on val18 (think2048 had 7), do not submit.

## No task-specific hints
No file names, function names or fixes from any public task are in the prompts.
