"""Phase 2.5 stub — does NOT train. Documents the future LoRA pipeline."""
from __future__ import annotations

def main() -> None:
    print("LoRA training is deferred.")
    print("1) Prefer Phase 2.1–2.4 agents first.")
    print("2) Collect trajectories on public tasks when snapshots/GPU available.")
    print("3) Train PEFT adapters; write to adapters/<name>/")
    print("4) Reference adapter: in agent.yaml / sub_agents/*.yaml")
    print("See experiments/lora/NOTES.md")

if __name__ == "__main__":
    main()
