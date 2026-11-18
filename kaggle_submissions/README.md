# kaggle_submissions/

**Source of truth for what you upload.** Edit agent configs here, zip locally, upload to Kaggle. Do **not** commit `.zip` files.

> **IMPORTANT — team:** Download the Kaggle **dataset** for local work. Full size is **~20–21 GB** (includes `snapshots/`). Team standard: selective **~880 MB** in `data/raw/` (skip `snapshots/`). See [README §2.4](../README.md#24-competition-data--required-team).

| Folder | Phase | What it is |
|---|---|---|
| `phase1_baseline/` | **Phase 1** | Minimal baseline. Scored **0.12**. |
| `phase2_prompting_v1/` | **Phase 2** | Plan–act–verify. Scored **0.06**. Do not resubmit. |
| `phase2_fast_v1/` | **Phase 2** | Fast single agent. Scored **0.12** (tied). Do not resubmit. |
| `phase2_fast_v2/` | **Phase 2** | 15-call cap. Scored **0.08**. Do not resubmit. |
| `phase2_fast_v3/` | **Phase 2** | Submitted Oct 31. 6 min session. Ref 57859685. Do not re-upload. |
| `phase2_fast_v4/` | **Phase 2** | Scored **0.13** (tied v3). Do not resubmit. |
| `phase2_fast_v5/` | **Phase 2** | Correctness gate + think 256. Upload only if dry-run `14371` PASS. |
| `phase2_retrieval_v2/` | **Phase 2** | Graph + cookbooks. Scored **0.12** (ref 58038995). Do not resubmit. |
| `phase2_multagent_v1/` | **Phase 2** | Two-agent pipeline (owner **Rajesh**; Kaggle upload **Sneha** — Rajesh access issue). Architecture complete. Dry-run pending. |
| `phase2_rajesh_verify_loop_v1/` | **Phase 2** | Rajesh arch 2: repro-first edit/recheck loop (single agent). Dry-run pending. |
| `phase2_rajesh_critic_v1/` | **Phase 2** | Rajesh arch 3: coder + read-only post-edit reviewer (`agent_tool`). Dry-run pending. |
| `evidence/` | After scores | Kaggle screenshots only |
| `HOW_TO_SUBMIT_BASELINE.md` | — | Zip + upload steps |

## Notebooks (team rule — read before you push)

| Keep in repo | Purpose |
|---|---|
| [`../notebooks/group4_gemma4_agent.ipynb`](../notebooks/group4_gemma4_agent.ipynb) | Bible — exploration / phase notes |
| [`../notebooks/group4_kaggle_5task_dryrun.ipynb`](../notebooks/group4_kaggle_5task_dryrun.ipynb) | **Only** dry-run template for **any** agent |

**Do not** add or commit per-agent dry-run notebooks (e.g. `…_names_first.ipynb`, `…_retrieval.ipynb`).  
Multi-agent folders (`sub_agents/`, extra prompts): generate Cell 1 with `python3 scripts/make_dryrun_cell1.py <folder>` (or `--notebook-out file.ipynb` for a ready-to-upload copy); Cell 2 writes `EXTRA_FILES`.  
On Kaggle: upload/open the **canonical** dry-run → change Cell 1 only (`SUBMISSION = 'phase2_your_folder'`) → Save & Run All → paste the Kaggle version URL in `evidence/EVIDENCE_TODO.md`.

Full rule: [README §2.3](../README.md#23-notebooks).

Kaggle requires the upload filename **`submission.zip`**.

Extras (budgets / LoRA scaffold only): [`../experiments/`](../experiments/README.md)  
Tracking / scores: [`../logs/experiments/`](../logs/experiments/)
