#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers — make.fun entry.

Writes one original fortune-cookie line for a software engineer to
/output/entry.txt (the grader's path), or to entry.txt beside this
script when /output does not exist (local runs).

Deterministic: no network, no randomness, no input. One fixed line.
"""

import os
import sys

FORTUNE = (
    "You will spend a week hunting a bug caused by a missing "
    "semicolon in a language with no semicolons."
)


def output_path():
    """Pick the grader path when available, else a local entry.txt."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    line = FORTUNE.strip()
    assert 1 <= len(line) <= 120, "fortune must be 1-120 characters"
    assert "\n" not in line, "fortune must be a single line"
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
