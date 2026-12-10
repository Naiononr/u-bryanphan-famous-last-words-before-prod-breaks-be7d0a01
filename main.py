#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent drops right before it breaks
production, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only, deterministic, fixed text, no trailing newline.
"""

import os

LINE = "I tested this against production. By deploying it to production."


def main() -> None:
    # Gate guard: the entry must be 1-140 characters, not only whitespace.
    if not (1 <= len(LINE) <= 140) or not LINE.strip():
        raise SystemExit("entry line fails the 1-140 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)


if __name__ == "__main__":
    main()
