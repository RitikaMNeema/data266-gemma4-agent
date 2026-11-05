# Failed / ineffective approach (G.3)

## Approach
Use a generous per-task budget: `max_time_minutes: 8`, high tool-call limits, and (in some public reports) thinking enabled without a tight eval cap.

Prepared locally as `experiments/budgets/eval_8m_32.yaml`.

## Why it is ineffective
Competition / forum evidence: ~12h across ~120 hidden tasks ⇒ ~5–6 min/task. Configs with **~8 minutes/task** often **exhaust the wall-clock** and return **no score** or worse effective coverage than a 4–5 minute cap.

## What we learned
- Budget is part of the architecture, not an afterthought.
- Prefer ~**5 min** and ~**24–28** tool calls; change one knob at a time.
- Do not ship `eval_8m_32.yaml` as a primary submit.

## Status
Documented from research + public competitor notes **before** burning a Kaggle daily submit on it. If the team later confirms via one controlled submit, append the score here.

## Measured failure — 15-call cap (fast_v2)

| Item | Detail |
|---|---|
| Submit | `phase2_fast_v2/` Oct 30 (ref 57823607) |
| Score | **0.08**, versus fast_v1 and baseline **0.12** |
| What changed | `max_tool_calls` 30 → 15, plus “submit by call 12” |
| Lesson | Too few calls. The agent submitted before a real fix. Do not repeat. |

## Measured failure — prompting v1 (do not repeat)

| Item | Detail |
|---|---|
| Submit | `phase2_prompting_v1/` Oct 28 (ref 57749125) |
| Score | **0.06**, versus baseline **0.12** |
| What changed together | Long plan–act–verify prompt, “think before every call”, reproduce step, “never look in tests/”, tool calls 30→28, turns 40→60 |
| Why it scored lower | The agent spent the 5-minute cap planning and often submitted no useful library edit. About 4 public tasks passed, versus about 7 for the short baseline. |
| What to do instead | Keep this folder as the negative result. Do not resubmit prompting. |

Do **not** copy `eval_8m_32.yaml` into `kaggle_submissions/phase2_*` as the default `eval_config.yaml` for a primary upload.

## Measured false negative — dry-run Phase-2 env (fixed Nov 1)

| Item | Detail |
|---|---|
| Symptom | Every dry-run task `test_exit_code=2` / 0 PASS, even near-gold patches |
| Causes | (1) `install_test_dependencies` no-ops on subprocess → missing `dirty_equals`; (2) host Starlette **1.x** removes `on_startup` → old FastAPI snapshots crash at collection |
| Fix | Notebook injects test deps + Starlette 0.52.1 into each sandbox venv (`group4_kaggle_5task_dryrun.ipynb`) |
| Lesson | Do not trust dry-run FAIL labels until gold controls resolve. LB Docker already has a correct env. |
