#!/usr/bin/env python3
"""Validate a Gemma 4 Developer Agent submission package or submission.zip."""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError as exc:  # pragma: no cover
    raise SystemExit("PyYAML is required: pip install pyyaml") from exc

PERMITTED_MODELS = {
    "gemma-4-31B-it",
    "gemma-4-31B-it-qat-w4a16",
    "gemma-4-31b-it",
    "gemma-4-31b-it-qat-w4a16",
    "gemma-4-31b-it-qat-w4a16-ct",
    "gemma-4-26B-A4B-it",
    "gemma-4-26B-A4B-it-qat-w4a16",
    "gemma-4-26b-a4b-it",
    "gemma-4-26b-a4b-it-qat-w4a16",
    "gemma-4-26b-a4b-it-qat-w4a16-ct",
    "gemma-4-E2B-it",
    "gemma-4-E2B-it-qat-w4a16",
    "gemma-4-e2b-it",
    "gemma-4-e2b-it-qat-w4a16",
    "gemma-4-e2b-it-qat-w4a16-ct",
    "gemma-4-E4B-it",
    "gemma-4-E4B-it-qat-w4a16",
    "gemma-4-e4b-it",
    "gemma-4-e4b-it-qat-w4a16",
    "gemma-4-e4b-it-qat-w4a16-ct",
}

DEFAULT_MODEL = "gemma-4-31b-it-qat-w4a16-ct"
MAX_ARCHIVE_BYTES = 3 * 1024 * 1024 * 1024  # competition LoRA upper band
SECRET_NAME_HINTS = (
    "id_rsa",
    "id_ed25519",
    ".pem",
    ".p12",
    "credentials",
    "secrets.json",
    "kaggle.json",
    ".env",
)
SECRET_CONTENT_PATTERNS = [
    re.compile(r"-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----"),
    re.compile(r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*['\"][^'\"]{12,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
]


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.info: list[str] = []

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    def note(self, msg: str) -> None:
        self.info.append(msg)

    def dump(self) -> None:
        for line in self.info:
            print(f"[INFO] {line}")
        for line in self.warnings:
            print(f"[WARN] {line}")
        for line in self.errors:
            print(f"[ERROR] {line}")
        if self.errors:
            print(f"\nFAILED with {len(self.errors)} error(s).")
        else:
            print("\nPASSED validation.")


def _load_yaml_text(text: str) -> Any:
    # Competition packages use !include tags; treat them as plain strings for structure checks.
    class IncludeLoader(yaml.SafeLoader):
        pass

    def include_ctor(loader: yaml.SafeLoader, node: yaml.Node) -> str:
        return f"!include {loader.construct_scalar(node)}"

    IncludeLoader.add_constructor("!include", include_ctor)
    return yaml.load(text, Loader=IncludeLoader)


def _resolve_include(value: Any) -> str | None:
    if isinstance(value, str) and value.startswith("!include "):
        return value[len("!include ") :].strip()
    return None


def _collect_models(node: Any, found: set[str]) -> None:
    if isinstance(node, dict):
        if "model" in node and isinstance(node["model"], str):
            found.add(node["model"].strip())
        for value in node.values():
            _collect_models(value, found)
    elif isinstance(node, list):
        for item in node:
            _collect_models(item, found)


def _scan_text_for_secrets(path: str, text: str, report: Report) -> None:
    for pattern in SECRET_CONTENT_PATTERNS:
        if pattern.search(text):
            report.error(f"Possible secret content in {path}")
            return


def validate_package_dir(package_dir: Path, report: Report) -> dict[str, Any]:
    package_dir = package_dir.resolve()
    agent_path = package_dir / "agent.yaml"
    if not agent_path.is_file():
        report.error(f"Missing required root agent config: {agent_path}")
        return {}

    agent_text = agent_path.read_text(encoding="utf-8")
    agent_data = _load_yaml_text(agent_text)
    if not isinstance(agent_data, dict):
        report.error("agent.yaml did not parse to a mapping")
        return {}

    models: set[str] = set()
    _collect_models(agent_data, models)

    # Also scan sub_agents if present.
    sub_dir = package_dir / "sub_agents"
    if sub_dir.is_dir():
        for yaml_file in sorted(sub_dir.glob("*.yaml")):
            data = _load_yaml_text(yaml_file.read_text(encoding="utf-8"))
            _collect_models(data, models)

    if not models:
        report.error("No model: declarations found")
    elif len(models) != 1:
        report.error(f"Exactly one base model required; found {sorted(models)}")
    else:
        model = next(iter(models))
        report.note(f"Model: {model}")
        if model not in PERMITTED_MODELS:
            report.error(f"Model not in permitted set: {model}")
        elif model != DEFAULT_MODEL:
            report.warn(f"Model is permitted but not the team default {DEFAULT_MODEL}")

    required_includes = []
    for key in ("instruction", "generate_content_config"):
        include = _resolve_include(agent_data.get(key))
        if include:
            required_includes.append(include)
        else:
            report.warn(f"agent.yaml key '{key}' is not an !include path")

    for rel in required_includes:
        target = package_dir / rel
        if not target.is_file():
            report.error(f"Missing include file referenced by agent.yaml: {rel}")
        else:
            report.note(f"Include OK: {rel}")

    eval_path = package_dir / "eval_config.yaml"
    if eval_path.is_file():
        eval_data = _load_yaml_text(eval_path.read_text(encoding="utf-8"))
        evaluation = (eval_data or {}).get("evaluation", {}) if isinstance(eval_data, dict) else {}
        report.note(
            "Budget: "
            f"timeout_seconds={evaluation.get('timeout_seconds')}, "
            f"max_tool_calls={evaluation.get('max_tool_calls')}, "
            f"max_time_minutes={evaluation.get('max_time_minutes')}, "
            f"max_turns={evaluation.get('max_turns')}"
        )
    else:
        report.warn("eval_config.yaml missing (optional but recommended)")

    # Adapter references / directories
    adapter_refs: list[Path] = []
    for pattern in ("**/adapter_config.json",):
        adapter_refs.extend(package_dir.glob(pattern))

    for cfg in adapter_refs:
        adapter_dir = cfg.parent
        weights = adapter_dir / "adapter_model.safetensors"
        if not weights.is_file():
            report.error(
                f"Adapter incomplete: {adapter_dir.relative_to(package_dir)} "
                "has adapter_config.json but missing adapter_model.safetensors"
            )
        else:
            report.note(f"Valid adapter pair: {adapter_dir.relative_to(package_dir)}")

    # Secret filename scan in package tree
    for path in package_dir.rglob("*"):
        if not path.is_file():
            continue
        name = path.name.lower()
        if any(hint in name for hint in SECRET_NAME_HINTS):
            report.error(f"Secret-like filename in package: {path.relative_to(package_dir)}")
        if path.suffix.lower() in {".md", ".yaml", ".yml", ".json", ".txt", ".py", ".env"}:
            try:
                _scan_text_for_secrets(str(path.relative_to(package_dir)), path.read_text(encoding="utf-8", errors="ignore"), report)
            except OSError:
                report.warn(f"Could not read {path}")

    root_yamls = [p for p in package_dir.glob("*.yaml") if p.name.endswith("agent.yaml") or p.name == "agent.yaml"]
    # Count root agent configs: agent.yaml and *agent.yaml at package root excluding eval_config
    agent_roots = [p for p in package_dir.glob("*.yaml") if "agent" in p.stem and p.name != "eval_config.yaml"]
    if len(agent_roots) != 1 or agent_roots[0].name != "agent.yaml":
        report.error(
            f"Exactly one root agent config required named agent.yaml; found {[p.name for p in agent_roots]}"
        )
    else:
        report.note("Exactly one root agent.yaml")

    return {"models": models, "package_dir": package_dir}


def validate_zip(zip_path: Path, report: Report) -> None:
    zip_path = zip_path.resolve()
    if not zip_path.is_file():
        report.error(f"ZIP not found: {zip_path}")
        return

    size = zip_path.stat().st_size
    report.note(f"Archive size: {size} bytes ({size / (1024 * 1024):.2f} MiB)")
    if size > MAX_ARCHIVE_BYTES:
        report.error(f"Archive exceeds {MAX_ARCHIVE_BYTES} bytes limit")
    if size == 0:
        report.error("Archive is empty")

    with zipfile.ZipFile(zip_path, "r") as zf:
        names = zf.namelist()
        report.note(f"Archive members: {len(names)}")
        if "agent.yaml" not in names:
            # Detect common mistake: nested directory root
            nested = [n for n in names if n.endswith("/agent.yaml") or n.count("/") == 1 and n.endswith("agent.yaml")]
            if nested:
                report.error(
                    "agent.yaml is not at archive root (nested package). "
                    f"Found: {nested[:5]}"
                )
            else:
                report.error("Archive root is missing agent.yaml")
        else:
            report.note("agent.yaml present at archive root")

        for name in names:
            lower = name.lower()
            if any(hint in lower for hint in SECRET_NAME_HINTS):
                report.error(f"Secret-like member in archive: {name}")

        # Parse root agent.yaml from zip and check includes exist as members
        try:
            agent_text = zf.read("agent.yaml").decode("utf-8")
        except KeyError:
            return
        agent_data = _load_yaml_text(agent_text)
        models: set[str] = set()
        _collect_models(agent_data, models)
        if len(models) != 1:
            report.error(f"ZIP agent.yaml models invalid: {sorted(models)}")
        else:
            model = next(iter(models))
            if model not in PERMITTED_MODELS:
                report.error(f"ZIP model not permitted: {model}")

        if isinstance(agent_data, dict):
            for key in ("instruction", "generate_content_config"):
                include = _resolve_include(agent_data.get(key))
                if include and include not in names:
                    report.error(f"ZIP missing include member: {include}")

        # Adapter pairs inside zip
        adapter_cfgs = [n for n in names if n.endswith("adapter_config.json")]
        for cfg in adapter_cfgs:
            weights = str(Path(cfg).with_name("adapter_model.safetensors")).replace("\\", "/")
            if weights not in names:
                report.error(f"ZIP adapter incomplete: {cfg} without {weights}")

        # Content scan for text-like members
        for name in names:
            if name.endswith("/"):
                continue
            if Path(name).suffix.lower() not in {".md", ".yaml", ".yml", ".json", ".txt", ".py", ".env", ""}:
                continue
            try:
                raw = zf.read(name)
            except Exception:
                continue
            if len(raw) > 2_000_000:
                continue
            try:
                text = raw.decode("utf-8")
            except UnicodeDecodeError:
                continue
            _scan_text_for_secrets(name, text, report)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--package-dir",
        type=Path,
        default=None,
        help="Directory containing agent.yaml (pre-zip validation)",
    )
    parser.add_argument(
        "--zip",
        type=Path,
        default=None,
        help="Path to submission.zip",
    )
    args = parser.parse_args(argv)

    if not args.package_dir and not args.zip:
        parser.error("Provide --package-dir and/or --zip")

    report = Report()
    if args.package_dir:
        report.note(f"Validating package dir: {args.package_dir}")
        validate_package_dir(args.package_dir, report)
    if args.zip:
        report.note(f"Validating zip: {args.zip}")
        validate_zip(args.zip, report)

    report.dump()
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
