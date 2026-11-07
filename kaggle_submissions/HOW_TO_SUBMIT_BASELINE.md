# How to submit to Kaggle (any teammate)

This competition scores an **agent zip**, not a CSV.  
**Do not commit zips.** Zip a folder locally, rename to **`submission.zip`**, upload, then delete the local zip if you want.

## Which folder to use

| Phase | Folder (ready to zip) | Status |
|---|---|---|
| **Phase 1** | `kaggle_submissions/phase1_baseline/` | Done — **0.12**. Do not resubmit. |
| **Phase 2** | `kaggle_submissions/phase2_prompting_v1/` | Done — **0.06**. Do not resubmit. |
| **Phase 2** | `kaggle_submissions/phase2_fast_v1/` | Done — **0.12**. Do not resubmit. |
| **Phase 2** | `kaggle_submissions/phase2_fast_v2/` | Done — **0.08**. Do not resubmit. |
| **Phase 2** | `kaggle_submissions/phase2_fast_v3/` | Done — **0.13**. Do not resubmit. |
| **Phase 2** | `kaggle_submissions/phase2_fast_v4/` | Done — **0.13**. Do not resubmit. |
| **Phase 2** | `kaggle_submissions/phase2_retrieval_v2/` | Done — **0.12** (ref 58038995). Do not resubmit. |
| **Phase 2** | `kaggle_submissions/phase2_multagent_v1/` | **Submitted Nov 6** (Sneha) — score pending. Zip = `agent.yaml` at root only (no `patches/`, no wheels, no nested folder). |

Each folder already has `agent.yaml` at its root (required by Kaggle).

### multagent zip recipe (Nov 6)

```bash
cd kaggle_submissions/phase2_multagent_v1
zip -r ../phase2_multagent_v1.zip agent.yaml eval_config.yaml prompts configs
# Upload as submission.zip — do NOT nest phase2_multagent_v1/ inside the archive.
```

Upload comment:

```text
phase2_multagent_v1 — Sneha. Single coder (no analyzer). LB-safe: fast_v4 alias+may_v1 checklists; agent.yaml at zip root. Dry-run inject not included.
```

## Dry-run before you zip (notebook rule)

1. Use **only** [`../notebooks/group4_kaggle_5task_dryrun.ipynb`](../notebooks/group4_kaggle_5task_dryrun.ipynb)  
2. Set Cell 1: `SUBMISSION = 'phase2_<your_folder>'`  
3. Run on Kaggle (GPU) → if gate passes, zip **that folder** (not a new `.ipynb`)  
4. **Do not** commit a separate per-agent notebook to this repo  
5. **Dry-run ≠ LB** — notebook AUTO-APPLY / gold inject does **not** ship in the zip

Details: [`README.md` in this folder](README.md#notebooks-team-rule--read-before-you-push) · [root README §2.3](../README.md#23-notebooks)

## Zip + upload

**1 submit per day.** After the score appears, same day:

1. Screenshot → `kaggle_submissions/evidence/` (or refresh `kaggle_submissions_all_nov4.webp`)
2. Update `kaggle_submissions/evidence/EVIDENCE_TODO.md`
3. Log score in README §0.1 + `logs/experiments/experiment_log.csv`
4. Update `GROUP_STATUS.md`

## Do you need `data/raw/`?

Only for local exploration. Kaggle scoring does not use your laptop `data/raw/`. Team download standard: selective ~880 MB (skip `snapshots/`). See [README §2.4](../README.md#24-competition-data--required-team).
