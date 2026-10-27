# kaggle_submissions/

**Source of truth for what you upload.** Edit agent configs here, zip locally, upload to Kaggle. Do **not** commit `.zip` files.

> **IMPORTANT — team:** Download the Kaggle **dataset** for local work. Full size is **~20–21 GB** (includes `snapshots/`). Team standard: selective **~880 MB** in `data/raw/` (skip `snapshots/`). See [README §2.4](../README.md#24-competition-data--required-team).

| Folder | Phase | What it is |
|---|---|---|
| `phase1_baseline/` | **Phase 1** | Minimal baseline (also mirrored from `agent/baseline/`) |
| `phase2_prompting_v1/` | **Phase 2** | Plan–act–verify prompting |
| `phase2_retrieval_v1/` | **Phase 2** | + graph retrieval tools |
| `phase2_multagent_v1/` | **Phase 2** | Analyzer (read-only) + coder |
| `evidence/` | After scores | Kaggle screenshots only |
| `HOW_TO_SUBMIT_BASELINE.md` | — | Zip + upload steps |

```bash
cd kaggle_submissions/phase1_baseline
zip -r ../phase1_baseline.zip . -x '*.gitkeep' -x '.DS_Store' -x 'NOTES.md'
```

Extras (budgets / LoRA scaffold only): [`../experiments/`](../experiments/README.md)  
Tracking / scores: [`../logs/experiments/`](../logs/experiments/)
