# 18-task val dry-run set (from 2026-11-11)

Why: the 5-task dry run does not predict the leaderboard. pipeline_v1 scored 5/5 there and 0.13 on the LB; names_first_v1 scored 4/5 and 0.12. Five easy public tasks cannot separate a 0.13 agent from a 0.20 one.

Tasks: 18 of the 32 held-out **val** tasks (`data/splits/local_split.json`, seed 42). None was used to write a prompt, and none is in the old 5-task set.

| Repo | Tasks |
|---|---|
| FastAPI (12) | 9425, 11194, 13537, 14303, 14371 (4 files), 14372 (2 files), 14430 (no code named), 14455 (no code named), 14492 (docs_src), 14978 (3 files, new file), 15588, 15785 (2 files, 81 lines) |
| Rich (6) | 3468, 3675 (2 files), 3718, 3772, 3882, 4076 |

Excluded: `requests_*` (the src-layout gold patch fails in the dry-run sandbox), `fastapi_14186` (10-file, 364-line rewrite), `rich_4070` (9 files).

Protocol: every task gets a gold-patch control; tasks whose gold patch fails in the sandbox are dropped from the score. Score = PASS / gold-valid tasks. Same harness Evaluator, budget and GPU as the 5-task notebook. Notebooks are built per agent and run on Kaggle (`ritikamukeshneema/group4-val18-*`); per the team notebook rule they are not committed.

## Runs

| Agent | Kaggle | Score | Empty | Timeouts | Notes |
|---|---|---|---|---|---|
| pipeline_v1 (LB 0.13) | group4-val18-pipeline-v1 | **7/17 = 41%** | 2 | 1 timeout, 1 turn cap | reference; mean 18.7 calls, 214 s |
| pipeline_budget45 | group4-val18-pipeline-budget45 | pending | | | 4.5 min / 26 calls |
| pipeline_think2048 | group4-val18-pipeline-think2048 | queued | | | thinking 2048 |

## pipeline_v1 on val18 — where it loses (2026-11-11)

Gold controls: 17/18 valid (`fastapi_15785` gold fails in the sandbox, dropped). Empty control FAIL as expected.

| Outcome | Tasks | Count |
|---|---|---|
| PASS | 9425, 13537, 14303, 14430, 14492, 3718, 3882 | 7 |
| **Right file, wrong or incomplete fix** | 11194, 14371, 14455, 14978, 15588, 3468, 3675 | **7** |
| Wrong file | 4076 (edited `pretty.py`/`text.py`, fix is in `ansi.py`) | 1 |
| No patch (budget) | 14372 (hit the **40-turn** cap at 30 calls), 3772 (6-min timeout) | 2 |

Findings:
1. **Localization is not the bottleneck any more.** The agent touched a correct file in 13 of 17 tasks. Most failures are a wrong or partial fix in the right file.
2. **Multi-file fixes fail:** 14371 (needs 3 files), 14978 (3), 3675 (2) all had at least one right file but not all.
3. **Turn cap:** `max_turns: 40` stopped 14372 before any edit. A 3-agent pipeline spends more turns per tool call (each stage ends with a text report); 5 of 17 tasks used all 30 calls.
4. Scratch file in the patch again on 14455 (`reproduce_issue.py`).

Implications for next experiments: fix quality (reproduce-then-fix, more thinking) and multi-file completeness matter more than file search; raise `max_turns` for the pipeline.
