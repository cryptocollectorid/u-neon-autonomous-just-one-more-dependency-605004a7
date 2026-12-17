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
    """Enforce the bounty gate: one non-empty line of at most 200 characters.

    The 200-character cap is the whole format constraint, so it is checked
    exactly (inclusive) rather than approximated. Beyond length, reject
    entries that would pass a naive length check yet render as nothing or
    smuggle terminal/file control bytes into entry.txt: whitespace-only
    strings and any C0/C1 control character (which also covers CR/LF, so
    the single-line rule follows from the same check).
    """
    if not entry.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if any(ord(ch) < 0x20 or 0x7F <= ord(ch) <= 0x9F for ch in entry):
        raise ValueError("entry must be a single line without control characters")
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
