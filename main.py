#!/usr/bin/env python3
"""What the Elevator Would Say - make.fun one-liner entry.

Writes a single line (at most 120 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python standard library only,
deterministic, no network access.
"""

import os

ENTRY = "Going up! I go up and down all day, every day, and I still haven't had a promotion."
# The joke: an elevator's whole life is going up and down, yet it never
# gets a promotion - the wordplay only works in the elevator's own voice.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # The grader reads entry.txt as a different user: force world-readable
    # mode so a restrictive umask (e.g. 0007 -> 0660) cannot lock it out.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
