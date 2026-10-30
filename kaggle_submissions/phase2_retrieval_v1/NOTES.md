# Phase 2.3 — Retrieval

Fast single-agent loop plus graph tools. Prompt rewritten on Oct 29 so it no longer uses the plan–act–verify text that scored 0.06.

One extra step versus `phase2_fast_v1`: `search_similar_code` on the symbol name, then the same edit and one targeted test. Neighbors only if the first hit is wrong.

**Not the next Kaggle upload.** Submit `phase2_fast_v1` first. Upload this folder only after that score is back, and only if it is above 0.12.
