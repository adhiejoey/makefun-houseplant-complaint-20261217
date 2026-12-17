#!/usr/bin/env python3
"""Receipts on the Pillow: one-line houseplant complaint comedy.

Stdlib only. The plant has been keeping evidence.
"""
import os
from pathlib import Path

# One line, under 140 characters, evidence attached.
ENTRY = "You watered the fake plant again; I kept the receipts on your pillow.\n"


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> None:
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")
    assert len(ENTRY) <= 140 and ENTRY.count("\n") == 1
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
