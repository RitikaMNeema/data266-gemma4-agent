# Dry run — `phase2_ritika_names_first_v1` (2026-11-04)

Notebook (historical): Kaggle `ritikamukeshneema/group4-dryrun-names-first-v1` (version 3) · GPU L4 x4, internet off.  
Repo copy of that per-agent notebook was removed — use canonical `notebooks/group4_kaggle_5task_dryrun.ipynb` for future dry-runs.

Budget matches the LB zip: 6 min / 30 tool calls per task. Tasks are local **val** tasks that no prompt was written for.

## Controls

| Control | Expected | Result |
|---|---|---|
| Gold patch `fastapi_14463` | PASS | PASS |
| Gold patch `fastapi_15589` | PASS | PASS |
| Gold patch `rich_2943` | PASS | PASS |
| Empty patch `fastapi_14463` | FAIL | FAIL |

Requests is excluded: in the subprocess sandbox the editable install of its `src/` layout does not take, so even the gold patch for `requests_6644` fails (tests import the host `requests`). Seen in version 2 of the run.

## Results — 4/5

| Task | Result | Tool calls | Time | Files edited | Reference patch file |
|---|---|---|---|---|---|
| `fastapi_14463` | PASS | 9 | 103 s | `fastapi/openapi/utils.py` (+ `repro.py`) | `fastapi/openapi/utils.py` |
| `fastapi_14873` | PASS | 27 | 224 s | `fastapi/routing.py` (+ `repro.py`) | `fastapi/routing.py` |
| `fastapi_15589` | PASS | 25 | 301 s | `fastapi/dependencies/utils.py` | `fastapi/dependencies/utils.py` |
| `rich_2943` | PASS | 16 | 119 s | `rich/style.py` | `rich/style.py` |
| `rich_3067` | FAIL | 27 | 246 s | `rich/markup.py` | `rich/highlighter.py` |

## Notes

- The one failure is a **localization error**: the agent edited the wrong file. `rich_3067` was also the task the offline study ranked hardest (wrong file at top-1 and top-5 for both names and grep).
- In 2 of 5 tasks the agent left a scratch `repro.py` in `/workspace`, so it ships in the patch despite the "/tmp only" rule. It did not break grading here, but it could on other tasks.
- No fast_v3 run on the same 5 tasks yet, so this does not show names-first beats fast_v3. Five tasks is also too few to separate the two (one task = 20%).
- Public FastAPI/Rich tasks may be in the model's training data; the hidden LB set is private repos.
