#!/usr/bin/env python3
"""Generate platform packages from the canonical ZERO-TO-MASTER.md file."""

from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "ZERO-TO-MASTER.md"

TARGETS = [
    ROOT / "integrations" / "openclaw" / "zero-to-master" / "references" / "ZERO-TO-MASTER.md",
    ROOT / "integrations" / "chatgpt" / "knowledge" / "ZERO-TO-MASTER.md",
]

def main() -> None:
    if not CORE.is_file():
        raise SystemExit(f"Canonical source not found: {CORE}")

    for target in TARGETS:
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(CORE, target)
        print(f"Synced: {target.relative_to(ROOT)}")

    print("ZERO-TO-MASTER platform packages are synchronized.")

if __name__ == "__main__":
    main()
