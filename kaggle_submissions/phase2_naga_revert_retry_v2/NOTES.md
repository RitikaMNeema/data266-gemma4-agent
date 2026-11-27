# Phase 2 — Naga Revert-and-Retry v2

**Owner:** Naga Sai Haritha Gottumukkala
**Architecture:** 2 — bounded safe restore-and-retry
**Parent:** `phase2_fast_v3`
**Status:** Implementation and planned smoke plus deterministic six-batch `val18` evaluation complete. Not submitted to the competition leaderboard.

## Change from v1

This reliability revision preserves the v1 architecture while making its prompt-controlled phases explicit: locate, snapshot, first edit, first test, conditional single-file revert, one revised edit/test, and one submission followed by a plain-text final response.

The revision addresses observed v1 failures generically: malformed `edit_file` argument recovery is bounded to one corrected call; repository scratch scripts and repeated reproduction rewrites are prohibited; failed checks must propagate a nonzero status; retry markers count only after snapshot and edit; and submission is called exactly once. It does not use `pytest --runxfail`.

Model, official tools, sampling, session time, tool-call budget, and turn budget remain identical to `phase2_fast_v3` and v1. No task-specific identifiers or solutions are included.

## Evaluation results

- Smoke run `20261123T185407Z`: v2 3/4 versus fast_v3 2/4 on four gold-valid tasks; complete evidence ZIP SHA-256 `8ae8f0526276cbc655c685c975a4213107988127f2c8a17de046e8841aaa5e27`. The retry sequence activated on 0/4 tasks.
- Final deterministic `val18`: six complete batches, exactly 17 tasks and 34 task-arm sessions, correct global order, and zero infrastructure errors.
- Scores: fast_v3 **9/17 (52.9%)**; v2 **5/17 (29.4%)**. Paired outcomes: 5 both-pass, 4 reference-only, 0 candidate-only, and 8 neither; exact two-sided sign-test p-value **0.125**.
- Telemetry: 0 retry-eligible failures, 0 restores, 0 revised second attempts, and therefore **0 genuine failure-triggered retry activations**. Snapshots were observed on 16/17 candidate sessions and first edits on 13/17, but those partial markers do not count as retries.
- Descriptive diagnostics: v2 averaged 17.47 tool calls and 204.56 wall seconds versus 16.94 calls and 170.54 seconds for fast_v3; v2 produced 4 empty patches versus 2 and hit the tool-call cap once. These observations may help explain the deployment's inefficiency but do not establish causation.

This is a negative result: the deployed v2 package did not improve on the unchanged reference. The experiment validates execution and comparison of the architecture, but it does not establish whether the conditional retry mechanism would help when genuinely triggered. No leaderboard-performance claim is made.

## Controlled retry-mechanism validation

An isolated temporary Git fixture exercised the frozen prompt's snapshot/revert commands and the frozen telemetry detector without changing the architecture, evaluator, or historical evidence. The 10 existing architecture regressions and four controlled cases all passed: **14/14 tests, zero failures**.

The controlled cases verified:

- an issue-matching first-test failure followed `snapshot → first edit → failed first test → revert → revised edit → passed second test → one submission`;
- a successful first test did not trigger a retry;
- an unrelated failure did not trigger a retry; and
- an attempted third edit/test made the protocol sequence invalid, enforcing the one-retry limit.

The valid controlled sequence restored the target file byte-for-byte before the revised edit, preserved an unrelated working-tree change, and retained the first attempt as a patch. This is deterministic mechanism evidence only. Genuine retry activations remained **0** in the completed 17-task Kaggle evaluation, so real-model end-to-end retry behavior is still unverified. The unrelated-failure fixture also showed that `retry_eligible_observed` can be true from snapshot/edit/nonzero-marker evidence even when the failure is semantically unrelated and no retry occurs; that field is marker-based telemetry, not proof that a retry should have been taken.

The six raw evidence ZIPs and generated aggregate artifacts are preserved outside Git. The strict aggregator and regression tests are under `experiments/naga_evaluation/`; evaluation notebooks are excluded under the team no-per-agent-notebook policy.
