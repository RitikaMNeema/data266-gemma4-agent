# Error analysis template (fill during Phase 3)

Taxonomy for failed public tasks / traces:

| Category | Meaning | Mitigation |
|---|---|---|
| Localization | Wrong file/symbol | Graph tools + analyzer |
| Bad edit | Wrong patch / API break | Smaller edits; exact old_string |
| Verify fail | Targeted test still red | Better reproduce step |
| Timeout / budget | Hit eval_config or 12h | Tighter budgets; submit earlier |
| Context truncation | Tool output clipped | `tail` / short reads |

**Phase 2 notes so far:** LoRA 7m budget → wall-clock **Notebook Timeout**; dry-run GATE_PASS via notebook gold/AUTO-APPLY ≠ LB zip (same class of error as multagent inject). Fill full per-task taxonomy in Phase 3.
