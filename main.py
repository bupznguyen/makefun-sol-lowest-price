#!/usr/bin/env python3
"""make.fun mini entry: one-line SOL lowest-price prediction.

Writes a single deterministic line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Stdlib only, no network, no reads outside
the repo. The line carries one exact price and a concrete reason.
"""

import os

ENTRY = (
    "Lowest $57.85: the $58.62 low got tested twice today "
    "and the 7-day slide keeps running."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") or "/output"
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    # Gate check: the line must be 1-180 chars of non-whitespace text.
    if not 1 <= len(ENTRY) <= 180 or not ENTRY.strip():
        raise SystemExit("entry line fails the 1-180 char gate")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
