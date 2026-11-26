#!/usr/bin/env python3
"""The Comment Above the Code — make.fun entry.

Writes a single line, as if it were the comment a developer left above
fragile production code, to <MAKEFUN_OUTPUT_DIR>/entry.txt.

Deterministic: the same fixed line on every run, no randomness, no
network, no input files. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable the grader sets ("/output" in
the grading sandbox); it is never deleted or emptied, only written into.
"""

import os
import sys

ENTRY = (
    "// Do not 'fix' the typo in the variable name. "
    "The database column is spelled the same wrong way."
)

MAX_CHARS = 200
OUTPUT_FILENAME = "entry.txt"


def validate(text: str) -> list[str]:
    """Return gate violations for *text* (empty list when it is valid)."""
    problems: list[str] = []
    if not (1 <= len(text) <= MAX_CHARS):
        problems.append(f"entry is {len(text)} chars, must be 1..{MAX_CHARS}")
    if not text.strip():
        problems.append("entry is only whitespace")
    return problems


def main() -> int:
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {entry_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
