# LoRA research notes (Group 4) — do not treat as “will score high”

Status: research + Kaggle train kernel scaffold. **No LB zip yet. No GROUP_STATUS / CSV update.**

## Verdict

**LoRA will not automatically score high.** Dummy / sample adapters can fail scoring. Weak issue→patch SFT rarely beats a tuned prompt agent. Trajectory SFT can help **only** with enough **resolved, harness-format** episodes and a local A/B that beats **0.13**.

## Sources checked

### Papers / literature
| Work | Takeaway for us |
|---|---|
| Hu et al., LoRA (ICLR 2022) | Freeze base; train low-rank A/B. Teaches habits/format more than new facts. |
| Dettmers et al., QLoRA (2023) | 4-bit NF4 + LoRA for memory; ~30% slower, fits L4-class GPUs. |
| Pan et al., SWE-Gym (2025) | SFT on **491 successful** agent trajectories → ~+12–14 absolute resolve on SWE-Bench Verified/Lite for open models. Data quality = resolved trajectories. |
| PEFT on APR (arXiv:2406.05639) | LoRA **rank 16** best in their sweep; larger rank ≠ better. |
| Trajectory curation for LoRA (2026) | At small N, quantity helps; at ~2k, quality filters matter (error-retry rate). |

### Competition rules
- Allowed base: `gemma-4-31b-it-qat-w4a16-ct` (our choice). One base model for all agents.
- Optional PEFT dirs: `adapters/<name>/{adapter_config.json, adapter_model.safetensors}`.
- YAML: `adapter: <name>` per agent/sub-agent.
- Zip ≤ 3 GiB; no symlinks / `../`; offline eval.

### Competition practice (public write-ups)
| Source | Takeaway |
|---|---|
| lspecian `docs/lora.md` | Train on **served QAT** dequantized to bf16. **Skip `k_proj`/`v_proj`** (HF vs vLLM V fuse). r=16, α=32, lr=1e-4. Assistant-turn loss only. Their RFT LoRAs: format fixes yes, resolve gains **flat/mixed**; oracle imitation **hurt**. Full 31B train ~99 GB → H200-class. |
| graphComp / similar | Keep only resolved trajectories; exclude holdout; probe that adapter changes greedy output before submit. |
| Kaggle forum | Official `sample_submission` **with dummy adapters FAILED**. Public **0.12** baselines often ship **without** `adapters/`. Early vLLM builds lacked Gemma4 LoRA; treat serving as a risk — always A/B. |
| Beginner guides | Prompts + budgets **before** LoRA. |

## Recipe we will follow (checklist)

1. [ ] Agent loop stable (we already have LB best **0.13** on fast_v3/v4).
2. [ ] Collect **resolved** trajectories with **ADK tools** (not OpenHands action schema).
3. [ ] Filter: pass tests, minimal diff, no holdout leakage.
4. [ ] Train: QAT base, targets `q_proj,o_proj,gate_proj,up_proj,down_proj`, r=16, α=32, lr=1e-4, 1–2 epochs, assistant-only loss.
5. [ ] Export PEFT folder; greedy probe w/ vs w/o adapter **must differ**.
6. [ ] Dry-run ≥4/5 **without** notebook inject cheating.
7. [ ] Holdout A/B ≥ baseline before spending the **1 submit/day**.
8. [ ] Never ship sample/dummy safetensors as an “improvement”.

## What this Kaggle kernel is

Kernel: https://www.kaggle.com/code/snehasjsu/group4-lora-train  
Notebook (repo): `notebooks/group4_lora_train.ipynb`  
Push folder: `~/Downloads/kaggle_lora_train/`  

- **GPU L4**, internet **OFF** (competition constraint — `enable_internet: true` → API 400).
- Modes: `smoke` / `qlora_short` / `traj_sft`.
- Prefers `trajectories_resolved.jsonl`; else weak gold-patch bootstrap (labeled unsafe for LB).
- Does **not** overwrite `gemma-notebook`. Does **not** auto-submit.

## Expectation for scores

| Adapter quality | Expected LB effect vs 0.13 |
|---|---|
| Dummy / sample | Fail or ≤ baseline |
| Smoke / 2-step toy | No lift — do not submit |
| Weak gold-patch SFT | Unlikely lift; format drift risk |
| On-policy resolved ADK trajectories at scale | Possible lift (literature); still must A/B |
| Off-policy oracle without recovery | Can **hurt** (lspecian rft3) |


## Offline Kaggle train gotchas (Nov 7 runs)
- Competition kernel: **internet must be OFF** (API 400 if ON).
- Install with `pip install --no-index --find-links=<wheelhouse> compressed-tensors loguru` — **do not** use `--no-deps`.
  `--no-deps` made `compressed_tensors` import fail on missing `loguru` (wheel is in the same house).
- Load QAT for PEFT with **`CompressedTensorsConfig(run_compressed=False)`** (unpack to bf16). PEFT has no native CT LoRA path.
- 31B unpacked on L4×4 is memory-tight; smoke uses short seq / 1 step.


## Smoke success (Nov 7 — ~7 min L4×4)
Kernel `snehasjsu/group4-lora-train` v9 **COMPLETE**.
- Unpack CT on CPU → shard GPUs → unwrap ClippableLinear → disable peft/torchao 0.10 trap → 1 train step.
- Trainable ~106M (0.33%), `train_sec` ~6s inside ~7 min wall (mostly load).
- Artifact: `~/Downloads/group4_lora_train_out/adapters/main_lora/` (~405 MB).

**Is 7 minutes enough?**  
- **Yes** for “train pipeline works on competition 31B QAT.”  
- **No** for a score lift. Public 31B LoRA SFT on trajectories is often **many hours** on L4×4 (e.g. ~9.5 h notebooks). SWE-Gym-style lifts need **hundreds of resolved ADK trajectories**, not 1 step on 4 gold patches.

### Issues found / fixed along the way
| Issue | Fix |
|---|---|
| Internet ON → API 400 | `enable_internet: false` |
| `pip trl` offline | use `transformers.Trainer` only |
| CT missing / `--no-deps` | `--find-links` + `loguru` |
| GPU OOM on unpack | CPU dequantize then dispatch |
| Vision `Gemma4ClippableLinear` | unwrap + language_model regex targets |
| peft vs torchao 0.10 | force `is_torchao_available=False` |

### Still open before any LB zip
1. ~~Build trajectories~~ → use public `adesolanke/gemma4-swe-agent-trajectories` (harness tool format). Wired in kernel **v10**.
2. Wait for v10 (`MODE=short`, ~60 steps on curated trajs) — expect longer than 7 min.
3. Greedy probe + dry-run A/B ≥ 0.13 before LB zip.
4. Optional later: `LORA_MODE=traj_sft` for a longer session if short A/B is promising.
