#!/usr/bin/env python3
"""Initialize Doors state without overwriting existing files."""

from pathlib import Path
import os
import shutil

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "assets" / "templates"
DEST = Path(os.environ.get("DOORS_HOME", str(Path.home() / ".doors"))).expanduser()
FILES = ("profile.md", "feedback.md", "history.md")


def main() -> int:
    DEST.mkdir(parents=True, exist_ok=True)
    created = []
    preserved = []

    for name in FILES:
        source = TEMPLATES / name
        target = DEST / name
        if target.exists():
            preserved.append(target)
            continue
        shutil.copyfile(source, target)
        created.append(target)

    for path in created:
        print(f"created: {path}")
    for path in preserved:
        print(f"preserved existing: {path}")

    print(f"\nEdit your profile: {DEST / 'profile.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
