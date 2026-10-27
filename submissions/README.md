# submissions/

Ready-to-zip agent folders. **Do not commit `.zip` files** — build locally, upload to Kaggle, discard.

| Folder | Phase | What it is |
|---|---|---|
| `phase1_baseline/` | **Phase 1** | Minimal baseline agent |
| `phase2_prompting_v1/` | **Phase 2** | Plan–act–verify prompting |
| `phase2_retrieval_v1/` | **Phase 2** | + graph retrieval tools |
| `phase2_multagent_v1/` | **Phase 2** | Analyzer (read-only) + coder |
| `evidence/` | After scores | Kaggle screenshots only |
| `HOW_TO_SUBMIT_BASELINE.md` | — | Zip + upload steps |

```bash
cd submissions/phase1_baseline
zip -r ../phase1_baseline.zip . -x '*.gitkeep' -x '.DS_Store'
```

Dev sources: `agent/baseline/` and `experiments/*` — sync into these folders before packaging (notebook has sync cells).
