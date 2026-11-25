# kaggle_submissions/

**Source of truth for what you upload.** Edit agent configs here, zip locally, upload to Kaggle. Do **not** commit `.zip` files.

> **IMPORTANT — team:** Download the Kaggle **dataset** for local work. Full size is **~20–21 GB** (includes `snapshots/`). Team standard: selective **~880 MB** in `data/raw/` (skip `snapshots/`). See [README §2.4](../README.md#24-competition-data--required-team).

| Folder | Phase | Architecture | What it is |
|---|---|---|---|
| `phase1_baseline/` | **Phase 1** | Baseline | Minimal baseline. Scored **0.12**. |
| `phase2_prompting_v1/` | **Phase 2** | Structured CoT | Plan–act–verify. Scored **0.06**. Do not resubmit. |
| `phase2_fast_v1/` | **Phase 2** | Fast loop | Fast single agent. Scored **0.12** (tied). Do not resubmit. |
| `phase2_fast_v2/` | **Phase 2** | Fast loop | 15-call cap. Scored **0.08**. Do not resubmit. |
| `phase2_fast_v3/` | **Phase 2** | Fast loop | Submitted Oct 31. 6 min session. Ref 57859685. Do not re-upload. |
| `phase2_fast_v4/` | **Phase 2** | Fast loop | Scored **0.13** (tied v3). Do not resubmit. |
| `phase2_retrieval_v2/` | **Phase 2** | Graph retrieval | Graph + cookbooks. Scored **0.12** (ref 58038995). Do not resubmit. |
| `phase2_multagent_v1/` | **Phase 2** | Multi-agent | Scored **0.08** (Nov 6 submit). Below fast **0.13**. Do not resubmit. |
| `phase2_lora_v1/` | **Phase 2** | LoRA | Scored **0.10** (ref 58147267; prior timeout 58114338). Below fast **0.13**. Do not resubmit. |
| `phase2_budgetfit_v1/` | **Phase 2** | Budget-Fit | Scored **0.13** (tied fast). Do not resubmit identical v1. |
| `phase2_budgetfit_v2/` | **Phase 2** | Budget-Fit | Scored **0.12** (below v1 0.13). Do not resubmit. |
| `phase2_ameya_budgetfit_v1/` | **Phase 2** | Budget-Fit (Ameya arch 1) | Ameya primary. Scored **0.18** (ref 58757014). |
| `phase2_ameya_staticgate_v1/` | **Phase 2** | Static-analysis gate (Ameya arch 2) | Compile/import gate after edits. Not submitted yet. |
| `phase2_ameya_surgical_v1/` | **Phase 2** | Surgical minimal-diff (Ameya arch 3) | Tiny diffs; no `write_file`. Not submitted yet. |
| `evidence/` | After scores | — | Kaggle screenshots only |
| `HOW_TO_SUBMIT_BASELINE.md` | — | — | Zip + upload steps |
| `HOW_TO_SUBMIT_LORA.md` | — | — | Large LoRA zip (≤3 GiB) submit path |

Notebook / version URLs → [`evidence/EVIDENCE_TODO.md`](evidence/EVIDENCE_TODO.md) only.

## Notebooks (team rule — read before you push)

| Keep in repo | Purpose |
|---|---|
| [`../notebooks/group4_gemma4_agent.ipynb`](../notebooks/group4_gemma4_agent.ipynb) | Bible — exploration / phase notes |
| [`../notebooks/group4_kaggle_5task_dryrun.ipynb`](../notebooks/group4_kaggle_5task_dryrun.ipynb) | **Only** dry-run template for **any** agent |

**Do not** add or commit per-agent dry-run notebooks (e.g. `…_names_first.ipynb`, `…_retrieval.ipynb`).  
On Kaggle: upload/open the **canonical** dry-run → change Cell 1 only (`SUBMISSION = 'phase2_your_folder'`) → Save & Run All → paste the Kaggle version URL in `evidence/EVIDENCE_TODO.md`.

Full rule: [README §2.3](../README.md#23-notebooks).

Kaggle requires the upload filename **`submission.zip`**.

Extras (budgets / LoRA research notes): [`../experiments/`](../experiments/README.md)  
Tracking / scores: [`../logs/experiments/`](../logs/experiments/)
