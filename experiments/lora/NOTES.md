# Phase 2.5 — LoRA (scaffold only — local)

**Status:** Prepared for later. No adapter weights in git (`*.safetensors` gitignored).  
**Do not** treat dummy sample LoRAs as an improvement.

## When to train
Only after prompting + retrieval + multi-agent plateau (README architecture rule).

## Planned layout (when trained)
```text
adapters/
  main_lora/
    adapter_config.json
    adapter_model.safetensors
  tool_lora/
    adapter_config.json
    adapter_model.safetensors
```
Reference in YAML: `adapter: main_lora` on coder / `adapter: tool_lora` on analyzer.

## Training sketch (future Kaggle GPU notebook)
1. Collect successful trajectories on public tasks (or public trajectory datasets).
2. PEFT LoRA on Gemma 4 31B QAT within competition rank limits.
3. Copy adapters into a `submissions/phase*` folder (or new phase folder), zip locally for Kaggle; keep one base model for all agents.

## Local stub
`train_lora_stub.py` — documents steps; does not download models or train.
