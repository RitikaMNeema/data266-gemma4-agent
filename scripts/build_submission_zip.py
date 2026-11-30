#!/usr/bin/env python3
"""Build competition submission.zip with agent.yaml at the archive root."""

from __future__ import annotations

import argparse
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PACKAGE = REPO_ROOT / "kaggle_submissions" / "phase2_ameya_budgetfit_v3"
DEFAULT_OUT = REPO_ROOT / "submission.zip"

# Files/dirs that may ship in the zip when present and valid.
INCLUDE_NAMES = {
    "agent.yaml",
    "eval_config.yaml",
    "configs",
    "prompts",
    "sub_agents",
    "skills",
    "adapters",
}


def _is_valid_adapter_dir(path: Path) -> bool:
    return (path / "adapter_config.json").is_file() and (path / "adapter_model.safetensors").is_file()


def stage_package(package_dir: Path, staging_dir: Path) -> list[str]:
    package_dir = package_dir.resolve()
    if not (package_dir / "agent.yaml").is_file():
        raise FileNotFoundError(f"Missing agent.yaml in {package_dir}")

    copied: list[str] = []
    staging_dir.mkdir(parents=True, exist_ok=True)

    for name in sorted(INCLUDE_NAMES):
        src = package_dir / name
        if not src.exists():
            continue
        if name == "adapters":
            # Copy only complete adapter subdirectories.
            dst_root = staging_dir / "adapters"
            dst_root.mkdir(exist_ok=True)
            any_valid = False
            for child in sorted(src.iterdir()):
                if child.is_dir() and _is_valid_adapter_dir(child):
                    shutil.copytree(child, dst_root / child.name, dirs_exist_ok=True)
                    copied.append(f"adapters/{child.name}/")
                    any_valid = True
            if not any_valid:
                # Do not ship an empty adapters/ directory.
                if dst_root.exists() and not any(dst_root.iterdir()):
                    dst_root.rmdir()
            continue

        dst = staging_dir / name
        if src.is_dir():
            shutil.copytree(src, dst, dirs_exist_ok=True)
            copied.append(f"{name}/")
        else:
            shutil.copy2(src, dst)
            copied.append(name)

    return copied


def write_zip_from_staging(staging_dir: Path, out_zip: Path) -> list[str]:
    if out_zip.exists():
        out_zip.unlink()
    members: list[str] = []
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(staging_dir.rglob("*")):
            if path.is_dir():
                continue
            arcname = path.relative_to(staging_dir).as_posix()
            zf.write(path, arcname=arcname)
            members.append(arcname)
    return members


def build(package_dir: Path, out_zip: Path, run_validate: bool = True) -> int:
    package_dir = package_dir.resolve()
    out_zip = out_zip.resolve()
    out_zip.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="gemma4_submit_") as tmp:
        staging = Path(tmp) / "staging"
        copied = stage_package(package_dir, staging)
        print("Staged:")
        for item in copied:
            print(f"  - {item}")
        members = write_zip_from_staging(staging, out_zip)
        print(f"Wrote {out_zip} ({out_zip.stat().st_size} bytes)")
        print("Archive root members (sample):")
        for name in members[:30]:
            print(f"  {name}")
        if "agent.yaml" not in members:
            print("ERROR: agent.yaml missing at zip root", file=sys.stderr)
            return 1

    if run_validate:
        # Import sibling validator without requiring install.
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from validate_submission_package import Report, validate_package_dir, validate_zip

        report = Report()
        validate_package_dir(package_dir, report)
        validate_zip(out_zip, report)
        report.dump()
        return 1 if report.errors else 0
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package-dir", type=Path, default=DEFAULT_PACKAGE)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--no-validate", action="store_true")
    args = parser.parse_args(argv)
    return build(args.package_dir, args.out, run_validate=not args.no_validate)


if __name__ == "__main__":
    sys.exit(main())
