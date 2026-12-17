#!/usr/bin/env python3
"""Write one deadpan line about needing just one more dependency."""

import os
from pathlib import Path

ENTRY = (
    "I need one more dependency to avoid writing three lines myself; "
    "it arrives with 214 transitive friends, a postinstall script, "
    "and veto power over my lockfile."
)


def validate(entry: str) -> str:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    # Ensure it encodes cleanly as UTF-8.
    entry.encode("utf-8")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
