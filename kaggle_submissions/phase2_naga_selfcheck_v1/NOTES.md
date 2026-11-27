# Phase 2 — Naga Self-Check v1

**Owner:** Naga Sai Haritha Gottumukkala

**Pod:** B

**Architecture:** 1 — structured final Git-diff self-check

**Parent:** `phase2_fast_v3` (LB **0.13**, ref 57859685)

**Status:** Implemented and evaluated in two separate Kaggle smoke comparisons on 2026-11-23. Not submitted to the competition leaderboard.

## Hypothesis

One structured review of the final working-tree diff, just before `submit_patch`, reduces polluted, malformed, or issue-inconsistent patches (scratch files, test edits, debug prints, whitespace errors, conflict markers, mismatched names or messages), and it costs few enough tool calls that tasks still reach submission.

## Exact change from fast_v3

Only `prompts/system.md` changes. Model, tools, sampling, and evaluation limits are identical (comments and the agent `name` differ).

| fast_v3 | selfcheck_v1 |
|---|---|
| Steps 1–4 | Identical text |
| Step 5: one targeted test; if it still fails as in the issue, make one more edit, then **submit** | Identical, except "submit" → "go to step 6". The one-more-edit retry is kept |
| Step 6: `submit_patch` | **New step 6: self-check** (below), then step 7: `submit_patch` |
| Stop rules (4 lines) | Same 4 lines + "run the self-check at most twice, at most one cleanup correction" |

### Self-check (new step 6)

1. One `run_command`:
   `cd /workspace && git status --short --untracked-files=all; git diff --check; echo "DIFF_CHECK_RC=$?"; git diff --stat; git diff | head -200`
   The `git diff --check` result is printed as `DIFF_CHECK_RC=<n>`, and the command itself exits 0, so the model is not told the tool failed.
2. The model compares the output with the issue: non-empty patch, library or `docs_src/` files only, no tests/config/scratch/debug changes, names and messages match the issue, nothing unrelated removed, `DIFF_CHECK_RC` is 0.
3. If something fails: at most ONE cleanup correction (delete a scratch file, remove a debug print, fix whitespace), then the same command once more. A cleanup is not a new fix: no change of approach, no new test, no revert.
4. `submit_patch`.

There is no revert-and-retry behaviour (that is Architecture 2).

## Unavoidable behavioural differences

- The self-check uses 1–3 of the same 30 tool calls (check, optional cleanup, optional re-check). Tasks that need almost every call may now hit the cap earlier. The evaluation reports tool calls and cap hits per task.
- All limits are prompt instructions. Nothing in the harness enforces "at most twice" or "one cleanup", so the model may not follow them. The evaluation detects whether the check ran by looking for `DIFF_CHECK_RC` in tool-call records, when the harness exposes them.
- Two fast_v3 exits skip the self-check on purpose, to keep baseline behaviour: "same tool call fails twice → submit" and "time is low → submit immediately".
- `git diff` does not show the contents of untracked files; `git status --untracked-files=all` lists them by name.

## Unchanged parameters

| Parameter | Value |
|---|---|
| Model | `gemma-4-31b-it-qat-w4a16-ct` |
| Tools | `run_command`, `read_file`, `edit_file`, `write_file`, `get_status`, `submit_patch` |
| Command timeout | 120 s |
| Session time | 6.0 min |
| Max tool calls | 30 |
| Max turns | 40 |
| Temperature / top-p / top-k | 0.2 / 0.95 / 40 |
| Max output tokens | 4096 |
| Thinking budget | 512, `include_thoughts: false` |

## Evaluation

Paired A/B against unmodified `phase2_fast_v3` with `experiments/naga_evaluation/fair_eval.py`. See `experiments/naga_evaluation/README.md` for the protocol, contamination safeguards, and Kaggle steps. Stages: `smoke5` → `val18` → `val32`, each started by hand.

## Current testing status

- Static checks (`fair_eval.py check --candidate phase2_naga_selfcheck_v1`): pass.
- Kaggle environment controls: completed for `smoke5`; 4/5 valid. `fastapi_14186` was excluded because the gold patch did not satisfy the verifier's required-test rule (46 passed, 6 skipped; required formfeed test was skipped).
- Historical A/B run `20261123T092803Z`: baseline 2/4 (50%); Self-Check 3/4 (75%). Mean tool calls 17.25 vs 12.50; mean wall time 236.50 s vs 140.47 s; empty patches 2 vs 0. Self-check was observed on 4/4 candidate tasks and 0/4 baseline tasks. The executed notebook is preserved with SHA-256 `9e85c19598d31ffaf88cb135f491131d4e8b9bf3d774cfc8b553155a92d901ff`; the original raw ZIP was not recovered.
- Separate evidence-completion run `20261123T194616Z`: baseline 3/4 (75%); unchanged Self-Check 2/4 (50%). Candidate mean wall time was 216.50 s/task and self-check was observed on 4/4 candidate tasks. Its complete evidence ZIP has SHA-256 `bdfeced3222667d9afdd26bc94a71dd45bbad2cb5610cb9bce0ebe0efb47126e`.
- The second run is not substituted for or merged with the historical run. Their differing outcomes are evidence of small-sample stochastic variability, not a general performance gain.
- Kaggle leaderboard: not submitted, no score.

Implementation and the planned smoke evaluation are complete. No performance-improvement claim is made.

## History

- `468e9a4`: first version. It removed fast_v3's one-more-edit retry and ran the diff review before the test. Corrected here so the self-check is the only major difference from fast_v3.
