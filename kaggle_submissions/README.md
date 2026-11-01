# kaggle_submissions/

**Source of truth for what you upload.** Edit agent configs here, zip locally, upload to Kaggle. Do **not** commit `.zip` files.

> **IMPORTANT — team:** Download the Kaggle **dataset** for local work. Full size is **~20–21 GB** (includes `snapshots/`). Team standard: selective **~880 MB** in `data/raw/` (skip `snapshots/`). See [README §2.4](../README.md#24-competition-data--required-team).

| Folder | Phase | What it is |
|---|---|---|
| `phase1_baseline/` | **Phase 1** | Minimal baseline. Scored **0.12**. |
| `phase2_prompting_v1/` | **Phase 2** | Plan–act–verify. Scored **0.06**. Do not resubmit. |
| `phase2_fast_v1/` | **Phase 2** | Fast single agent. Scored **0.12** (tied). Do not resubmit. |
| `phase2_fast_v2/` | **Phase 2** | 15-call cap. Scored **0.08**. Do not resubmit. |
| `phase2_fast_v4/` | **Phase 2** | **Next upload.** fast_v1 with session time 6 minutes. |
| `phase2_retrieval_v1/` | **Phase 2** | Graph tools. Hold until score > 0.12. |
| `phase2_multagent_v1/` | **Phase 2** | Analyzer + coder. Hold. |
| `evidence/` | After scores | Kaggle screenshots only |
| `HOW_TO_SUBMIT_BASELINE.md` | — | Zip + upload steps |

```bash
cd kaggle_submissions/phase2_fast_v4
zip -r ../submission.zip . -x '*.gitkeep' -x '.DS_Store' -x 'NOTES.md'
```

Kaggle requires the upload filename **`submission.zip`**.

Extras (budgets / LoRA scaffold only): [`../experiments/`](../experiments/README.md)  
Tracking / scores: [`../logs/experiments/`](../logs/experiments/)
