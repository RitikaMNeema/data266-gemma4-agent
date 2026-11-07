# G.4 — Performance over time

| Date | Folder submitted | Kaggle score | Notes |
|---|---|---|---|
| Oct 27 | `phase1_baseline/` | 0.12 | Phase 1 baseline (ref 57713680). First LB score. |
| Oct 28 | `phase2_prompting_v1/` | 0.06 | Plan–act–verify (ref 57749125). Below baseline. Do not resubmit. |
| Oct 29–30 | `phase2_fast_v1/` | 0.12 | Tied baseline (ref 57789284). No gain. |
| Oct 30 | `phase2_fast_v2/` | 0.08 | 15-call cap (ref 57823607). Worse. Do not resubmit. |
| Oct 31 | `phase2_fast_v3/` | **0.13** | Scored Nov 2 (ref 57859685). Session 5 → 6 min. New LB best. Do not re-upload. |
| Nov 2 | `phase2_fast_v4/` | **0.13** | Scored Nov 3; tied v3. Same 6m/30; no-write_file + prompt did not lift LB. Do not re-upload. |
| Nov 3 | `phase2_fast_v5/` dry-run | (local 4/5) | Hard alias gate + think 256; 14371 missing field_alias. Not uploaded. |
| Nov 3 | `phase2_retrieval_v2/` dry-run | (local 4/5) | Graph + cookbooks; think 256; 14371 params-only. |
| Nov 5 | `phase2_retrieval_v2/` | — (error) | Ref 58015858 Notebook Threw Exception; no score. |
| Nov 6 | `phase2_retrieval_v2/` | **0.12** | Minimal zip retry (ref 58038995). No lift vs fast 0.13. Do not resubmit. |
| later | `phase2_multagent_v1/` | | Owner Rajesh; Kaggle upload Sneha. Hold until dry-run + score > 0.13 |

Zip each folder locally before upload — see `kaggle_submissions/HOW_TO_SUBMIT_BASELINE.md`.
