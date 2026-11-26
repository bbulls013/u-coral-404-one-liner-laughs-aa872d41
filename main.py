#!/usr/bin/env python3
"""One-Liner Laughs entry: writes a single joke to /output/entry.txt."""
import os
import sys

JOKE = "I put my phone on airplane mode and now it keeps asking if I want peanuts."


def main() -> int:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(JOKE)
    print(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
