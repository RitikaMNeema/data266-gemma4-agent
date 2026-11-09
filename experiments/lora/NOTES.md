# Phase 2.5 — LoRA (scaffold only — local)

**Status:** Prepared for later. No adapter weights in git (`*.safetensors` gitignored).  
**Do not** treat dummy sample LoRAs as an improvement.

## Why optional (not done in Phase 2 local)

1. Architecture: LoRA **last**, after prompting / retrieval / multi-agent.  
2. No Kaggle scores yet — cannot measure uplift.  
3. Need passing trajectories before PEFT is worthwhile.  
4. Heavy compute. Course G.3 is covered by the four Phase 2 agents plus the failed prompting submit (0.06).  

See notebook **Phase 2.5** section for the same rationale.

## When to train
Only after prompting + retrieval + multi-agent plateau (README architecture rule) **and** baseline + Phase 2 scores exist.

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
3. Copy adapters into a `kaggle_submissions/phase*` folder, zip locally for Kaggle; keep one base model for all agents.

## Local stub
`train_lora_stub.py` — documents steps; does not download models or train.

## Research + Kaggle train kernel
See [`RESEARCH.md`](RESEARCH.md) (papers + forum + recipe checklist).
Notebook: `notebooks/group4_lora_train.ipynb` → Kaggle `snehasjsu/group4-lora-train`.
Internet must be **OFF** on competition kernels. Do not LB-submit smoke adapters.
