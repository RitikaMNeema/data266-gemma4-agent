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

## Measured no-lift — retrieval_v2 (Nov 5–6)

| Item | Detail |
|---|---|
| Submit | `phase2_retrieval_v2/` Nov 5–6 |
| First attempt | Ref **58015858** — Notebook Threw Exception; **no score** |
| Retry | Ref **58038995** — scored **0.12** |
| Versus | fast_v3 / fast_v4 LB best **0.13** |
| What changed | Graph tools + cookbooks + HARD STOP; think 256 |
| Lesson | Graph retrieval did **not** beat the short fast loop on public LB. Do not resubmit retrieval. Keep fast 0.13 as reference. |

## Ineffective dry-run path — multagent notebook inject (Nov 6)

| Item | Detail |
|---|---|
| Runs | Dry-run v1e **3/5**, v1f **2/5** (temp_pydantic poison), v1g **4/5**, v1h **3/5** (AUTO-APPLY abort) |
| Why ineffective for LB | Notebook AUTO-APPLY / gold re-verify **does not ship** in the agent zip. High dry-run ≠ LB score. |
| Extra failure modes | Agent freestyle on Path C/D; `temp_pydantic_v1_params` circular import; workspace not ready at `SubprocessManager.start` |
| What we shipped instead | LB-safe `phase2_multagent_v1` zip (single coder, fast_v4 alias/may_v1 checklists; no analyzer; no inject). |
| LB result | **0.08** (below fast **0.13**). Do not resubmit. |
| Lesson | Never treat harness-chase dry-runs as submit-ready. Self-contained zip still underperformed the short fast loop. |

## Measured no-lift — multagent_v1 LB (Nov 6–7)

| Item | Detail |
|---|---|
| Submit | `phase2_multagent_v1/` Nov 6 (Sneha upload; owner Rajesh) |
| Score | **0.08** vs fast_v3/v4 **0.13** |
| Evidence | `kaggle_submissions/evidence/multagent_v1_score_0.08.png` |
| Lesson | Multi / single-coder “LB-safe” package did not beat fast. Keep **0.13** as team best. Do not resubmit. |

## Measured failure — LoRA zip timeout (Nov 7–8)

| Item | Detail |
|---|---|
| Submit | `phase2_lora_v1` CLI pack (ref **58114338**) |
| Upload | **OK** — 374 MB LoRA zip accepted |
| Result | **Notebook Timeout** (no score) — exceeded ~12 h wall-clock |
| Root cause | `eval_config.yaml` was **7.0 min / 40 calls / 48 turns**. ~120 tasks × 7 min ≈ 14 h **before** LoRA slowdown. Same class of failure as the 8-minute budget. |
| Fix in repo | `eval_config.yaml` now **5.0 min / 30 calls / 40 turns**. Do **not** resubmit 7m/40. |
| Lesson | **Pre-submit gate:** `max_time_minutes ≤ 5.5` (prefer 5.0 with LoRA). Zip size ≠ score risk; **per-task budget** is. |

**G.3 note:** Failed/ineffective approaches documented: budget 8m, fast_v2, prompting, retrieval no-lift, multagent **0.08**, LoRA **timeout** (7m/40).
