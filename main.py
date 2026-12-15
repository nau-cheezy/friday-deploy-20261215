#!/usr/bin/env python3
"""Emit the Friday-deploy one-liner and guard its shape.

The joke lives in entry.txt: the deployer escapes at 4:59 on
Friday, reaches the lift, and the doors open on the whole team
coming back up, so the incident never has to be described. This
script only checks the bounty shape (one unpadded line, at most
140 characters, still a Friday deploy), copies the line byte for
byte to the output folder, and prints it. It never edits the
wording.

Standard library only, no network, no randomness, no clock, so
two runs always produce exactly the same bytes.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 140
# Friday and 4:59 are the load-bearing details: deploy any
# earlier and the team would still be at their desks.
REQUIRED_PHRASES = ("deployed", "Friday", "4:59")


def load_entry() -> str:
    """Read entry.txt beside this script, wherever we are run from."""
    here = Path(__file__).resolve().parent
    raw = (here / "entry.txt").read_text(encoding="utf-8")
    # The trailing newline is a file convention, not part of the
    # line; drop exactly one and let the checks catch anything else.
    return raw[:-1] if raw.endswith("\n") else raw


def check(entry: str) -> str | None:
    """Return a problem description, or None when the entry is fit."""
    if not entry.strip():
        return "entry.txt is empty"
    if "\n" in entry or "\r" in entry or entry != entry.strip():
        return f"entry must be one unpadded line (got {len(entry)} characters)"
    if len(entry) > MAX_CHARS:
        return f"entry has {len(entry)} characters, limit is {MAX_CHARS}"
    for phrase in REQUIRED_PHRASES:
        if phrase not in entry:
            return f"entry never says {phrase!r}"
    return None


def main() -> int:
    entry = load_entry()
    problem = check(entry)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1

    # The runner points MAKEFUN_OUTPUT_DIR at its collection
    # folder; local runs fall back to /output.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(entry + "\n", encoding="utf-8")
    os.chmod(out_path, 0o644)
    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
