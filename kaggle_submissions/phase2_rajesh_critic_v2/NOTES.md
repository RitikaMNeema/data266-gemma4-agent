# phase2_rajesh_critic_v2 — Post-edit critic, v2 (Rajesh arch 3)

**Status:** built; val18 dry-run pending.

Parent: `phase2_rajesh_critic_v1` (val18 6/17, 2 empty, 7/17 patches shipped scratch files; not submitted). Base agent, tools, budget (8 min / 28 calls) and sampling are unchanged from v1 / budgetfit_v9.

## Changes vs v1 (one per observed failure)
| v1 failure (val18) | v2 change |
|---|---|
| 7/17 patches shipped `reproduce_issue.py` / `repro.py` | Coder told never to write check scripts (inline `python3 -` heredoc only, as in verify_loop_v1, which had 0 polluted), **and** a cleanup call before `submit_patch`: list `??` files with `git status --short`, then `rm -f` the scratch ones |
| 6 tasks hit the 28-call cap, 2 ended empty | Reviewer capped at 2 calls (was 3; optional `read_file` removed); coder skips review after call 16 (was 20); FIX edits at most 2 (was 3) |
| first run 0/17 (YAML) | Quoted reviewer description from v1 (`b12f615`) kept |

## Gate
val18 at least 8/17 (v9 and verify_loop_v1) **and** 0 polluted patches. Otherwise do not submit.
