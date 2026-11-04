# Evidence Checklist

Screenshots for course grading (G.2 / G.4).

## All agents + score

| Agent | Score |
|---|---|
| `phase1_baseline` | **0.12** |
| `phase2_prompting_v1` | 0.06 |
| `phase2_fast_v1` | **0.12** |
| `phase2_fast_v2` | 0.08 |
| `phase2_fast_v3` | **0.13** |
| `phase2_fast_v4` | **0.13** |
| `phase2_fast_v5` | dry-run 4/5 (not submitted) |
| `phase2_retrieval_v1` | not submitted |
| `phase2_retrieval_v2` | dry-run 4/5 (not submitted) |
| `phase2_multagent_v1` | not submitted |

### Submissions screenshot

All scored LB submits (proof for table above):

<img src="kaggle_submissions_all_nov4.webp" alt="Kaggle submissions" width="720" />

---

## All agents (build → run → score)

| Agent | Built by | Ran / submitted by | Submit date | Score | Kaggle notebook URL | Version |
|---|---|---|---|---|---|---|
| `phase1_baseline` | Sneha | Ritika | Oct 27 | **0.12** | — | — |
| `phase2_prompting_v1` | Sneha | Ritika | Oct 28 | 0.06 | — | — |
| `phase2_fast_v1` | Sneha | Sneha | Oct 29–30 | **0.12** | https://www.kaggle.com/code/snehasjsu/gemma-notebook | |
| `phase2_fast_v2` | Sneha | Sneha | Oct 30 | 0.08 | https://www.kaggle.com/code/snehasjsu/gemma-notebook | |
| `phase2_fast_v3` | Sneha | Sneha | Oct 31 | **0.13** | https://www.kaggle.com/code/snehasjsu/gemma-notebook | |
| `phase2_fast_v4` | Sneha | Sneha | Nov 2 | **0.13** | https://www.kaggle.com/code/snehasjsu/gemma-notebook | |
| `phase2_fast_v5` | Sneha | Sneha (dry-run) | — | dry-run 4/5 | — | — |
| `phase2_retrieval_v1` | Sneha | — | — | not submitted | — | — |
| `phase2_retrieval_v2` | Sneha | Sneha (dry-run) | — | dry-run 4/5 | https://www.kaggle.com/code/snehasjsu/gemma-notebook | |
| `phase2_multagent_v1` | Sneha | — | — | not submitted | — | — |
| *(new agent)* | | | | | *(member notebook URL)* | |

**Version:** notebook Save number only (`N`). Full link = notebook URL + `/versions/N`. Leave blank for LB-only submits with no dry-run Save.

**Add a teammate row:** put their notebook URL in the URL column; fill Version after each Save.

---

## Day-by-day: what we built / what we ran

| Date | Folder / build | Kind | Result | Notes |
|---|---|---|---|---|
| **Oct 26** | `phase1_baseline/` | build | Zip ready | Minimal prompt + tools |
| **Oct 27** | `phase1_baseline/` | LB submit | **0.12** | ref `57713680` |
| **Oct 26–28** | `phase2_prompting_v1/` | build → LB | **0.06** | ref `57749125` |
| **Oct 26** | `phase2_retrieval_v1/` | build | Scaffold | Graph tools; not submitted |
| **Oct 26** | `phase2_multagent_v1/` | build | Scaffold | Coder+analyzer; not submitted |
| **Oct 29–30** | `phase2_fast_v1/` | build → LB | **0.12** | Tied baseline; ref `57789284` |
| **Oct 30** | `phase2_fast_v2/` | build → LB | **0.08** | 15-call cap; ref `57823607` |
| **Oct 31** | `phase2_fast_v3/` | build → LB | **0.13** | 6 min; ref `57859685` |
| **Nov 1** | `phase2_fast_v4/` | dry-run | 3/5 PASS, 5/5 clean | Fill Version in table above |
| **Nov 1** | `phase2_fast_v4/` chase | dry-run | 14371 / 14186 notebook-only PASS | Not in LB zip |
| **Nov 2** | `phase2_fast_v4/` | LB submit | **0.13** | Tied v3; scored Nov 3 |
| **Nov 3** | `phase2_retrieval_v2/` | dry-run | 4/5; 14371 params-only | Fill Version in table above |
| **Nov 3–4** | `phase2_fast_v5/` | dry-run | 4/5; 14371 pending | Confirm after GPU |
| *next GPU* | `phase2_fast_v5/` | dry-run → zip? | Upload only if **14371 PASS** | |
