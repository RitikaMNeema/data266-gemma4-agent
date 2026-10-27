# Phase 2.2 — Budget / sampling ablations (local prep)

Kaggle submit is off-limits for now. These configs are prepared for later one-knob experiments.

| Variant | max_time_minutes | max_tool_calls | Why |
|---|---|---|---|
| `eval_5m_28.json` / yaml in prompting | 5 | 28 | Research sweet spot (default for prompting_v1) |
| `eval_5m_24.yaml` | 5 | 24 | Slightly tighter tools |
| `eval_4m_28.yaml` | 4 | 28 | More tasks fit in 12h |
| `eval_8m_32.yaml` | 8 | 32 | **Ineffective candidate** — forum timeouts; see failed_approach.md |

Change **one** field per future Kaggle run.
