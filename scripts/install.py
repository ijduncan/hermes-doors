#!/usr/bin/env python3
"""Install Hermes Doors into Agent Skills-compatible harnesses."""

from __future__ import annotations

import argparse
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
TARGETS = {
    "hermes": Path.home() / ".hermes" / "skills" / "hermes-doors",
    "codex": Path.home() / ".agents" / "skills" / "hermes-doors",
    "claude": Path.home() / ".claude" / "skills" / "hermes-doors",
}
EXCLUDES = shutil.ignore_patterns(".git", "__pycache__", "*.pyc", ".DS_Store")


def install(target: Path, force: bool) -> None:
    if target.exists():
        if not force:
            raise FileExistsError(
                f"{target} already exists; preserve it or rerun with --force to replace the installed skill"
            )
        shutil.rmtree(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT, target, ignore=EXCLUDES)
    print(f"installed: {target}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--harness", choices=[*TARGETS, "all"], required=True)
    parser.add_argument("--force", action="store_true", help="replace an existing installed skill")
    args = parser.parse_args()

    names = list(TARGETS) if args.harness == "all" else [args.harness]
    try:
        for name in names:
            install(TARGETS[name], args.force)
    except FileExistsError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    subprocess.run([sys.executable, str(ROOT / "scripts" / "init_doors.py")], check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
