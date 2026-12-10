#!/usr/bin/env python3
"""Write the printer excuse line for the make.fun bounty.

The line is assembled from three spoken beats: who is waiting, what
the machine just did, and the reveal that lands on the last word.
Output is deterministic; no clock, network, or randomness is read.
"""

import os
import sys
from pathlib import Path

DEADLINE = "My one-page report is due in three minutes"
MACHINE = "and the printer finally started printing"
REVEAL = "somebody's birthday flyer from Tuesday"


def build_line() -> str:
    return f"{DEADLINE}, {MACHINE}, {REVEAL}."


def validate(line: str) -> list[str]:
    problems: list[str] = []
    if not 1 <= len(line) <= 160:
        problems.append(f"length {len(line)} outside 1-160")
    if "\n" in line or "\r" in line:
        problems.append("must be a single line")
    if line != line.strip():
        problems.append("leading or trailing whitespace")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("not valid UTF-8")
    lowered = line.lower()
    for stock in ("paper jam", "toner", "error code", "pc load letter"):
        if stock in lowered:
            problems.append(f"stock phrase: {stock}")
    if "three minutes" not in lowered:
        problems.append("deadline beat missing")
    if not lowered.endswith("tuesday."):
        problems.append("punchline must end the line")
    return problems


def destination() -> Path:
    override = os.environ.get("OUTPUT_DIR", "").strip()
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def save(line: str) -> Path:
    payload = (line + "\n").encode("utf-8")
    target = destination()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(payload)
        written = target
    except OSError:
        written = Path.cwd() / "entry.txt"
        written.write_bytes(payload)
    if written.read_bytes() != payload:
        raise OSError(f"readback mismatch at {written}")
    return written


def main() -> int:
    line = build_line()
    problems = validate(line)
    if problems:
        for problem in problems:
            print(f"gate: {problem}", file=sys.stderr)
        return 1
    written = save(line)
    print(line)
    print(f"wrote {written} ({len(line)} chars)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
