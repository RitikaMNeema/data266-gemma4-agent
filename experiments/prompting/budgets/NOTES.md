# Phase 2.2 — Budget / sampling ablations (local prep)

These configs are prepared for one-knob experiments. Copy a chosen yaml into the matching `submissions/phase2_*` folder as `eval_config.yaml`, then zip that folder for Kaggle.

| Variant | max_time_minutes | max_tool_calls | Why |
|---|---|---|---|
| `eval_5m_28.json` / yaml in prompting | 5 | 28 | Research sweet spot (default for prompting_v1) |
| `eval_5m_24.yaml` | 5 | 24 | Slightly tighter tools |
| `eval_4m_28.yaml` | 4 | 28 | More tasks fit in 12h |
| `eval_8m_32.yaml` | 8 | 32 | **Ineffective candidate** — forum timeouts; see failed_approach.md |

Change **one** field per future Kaggle run.
