"""Toddler's One-Line Negotiation entry: "Five Minutes in My Pocket".

The bounty asks for a single funny line, at most 120 characters, that a
toddler says while negotiating with a parent over bedtime, vegetables,
or one more story. This program holds that line, checks it against the
rules (one line, within the character cap, non-empty), prints it, and
writes it to entry.txt in MAKEFUN_OUTPUT_DIR (default /output) so the
scorer can read exactly what was entered.
"""

import os
import sys
from pathlib import Path

TITLE = "Five Minutes in My Pocket"
LINE = (
    "Daddy, yesterday you said five more minutes, so I saved them "
    "in my pocket. No take-backs, I'm spending them now."
)
MAX_CHARS = 120


def check(line: str) -> list[str]:
    """Return rule violations for a candidate line; empty means valid."""
    problems = []
    if not line.strip():
        problems.append("line is empty")
    if "\n" in line or "\r" in line:
        problems.append("line must stay truly one line")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} characters, cap is {MAX_CHARS}")
    return problems


def main() -> int:
    problems = check(LINE)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{TITLE}: {len(LINE)}/{MAX_CHARS} characters, one line, valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
