#!/usr/bin/env python3
"""Print one three-word production outage alert to /output/entry.txt.

The alert is exactly three words, followed by a brief parenthetical
reason, and the whole line is at most 140 characters.
"""

import os
import sys

ALERT = "Search Returns Salaries"
REASON = "autocomplete found HR's spreadsheet"
ENTRY = f"{ALERT} ({REASON})"


def output_dir() -> str:
    """Where entry.txt goes: argv[1], else $OUTPUT_DIR, else /output."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("OUTPUT_DIR", "/output")


def validate(entry: str) -> None:
    """Fail loudly rather than write an entry the gate would refuse."""
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-140")
    if not entry.strip():
        raise ValueError("entry is only white space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    alert, sep, rest = entry.partition(" (")
    if not sep or not rest.endswith(")") or len(rest) < 2:
        raise ValueError("entry needs a parenthetical reason")
    words = alert.split()
    if len(words) != 3:
        raise ValueError(f"alert has {len(words)} words, exactly 3 required")
    reason = rest[:-1]
    if not reason.strip() or "(" in reason or ")" in reason:
        raise ValueError("parenthetical reason must be brief plain text")


def main() -> int:
    validate(ENTRY)
    out = output_dir()
    # Create the output directory if needed; never remove it. Writing
    # entry.txt overwrites any stale copy, so fresh and populated
    # output directories produce byte-identical results.
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
