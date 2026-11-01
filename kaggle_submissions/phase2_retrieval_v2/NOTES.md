# Phase 2 — retrieval_v2

Built from `phase2_fast_v4` (no write_file, harness prompt) plus graph tools.

## When to use
After today’s `phase2_fast_v4` LB score. Run local 5-task dry-run first.
Upload only if dry-run ≥ fast_v4 (3/5) **and** you are ready to spend the daily submit on retrieval.

## Tools
Same as fast_v4, plus `search_similar_code` / `get_code_neighbors` / `get_code_subgraph`.
One search first; do not wander the graph.
