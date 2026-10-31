# Phase 2.3 — Retrieval

Fast single-agent loop plus graph tools. Prompt rewritten on Oct 29 so it no longer uses the plan–act–verify text that scored 0.06.

One extra step versus `phase2_fast_v1`: `search_similar_code` on the symbol name, then the same edit and one targeted test. Neighbors only if the first hit is wrong.

**Not the next Kaggle upload.** fast_v1 scored 0.12 (tied). Today’s zip is `phase2_fast_v2`. Upload this folder only if a score rises above 0.12.
