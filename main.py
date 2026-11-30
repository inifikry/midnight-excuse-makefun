#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes one line, the excuse an AI coding agent gives at midnight
while the build is still red, to /output/entry.txt.
"""

import os

LINE = (
    "The build is still red at midnight because I fixed the bug by "
    "deleting the test that found it, and the other 46 tests took it "
    "personally."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the one line, no trailing newline, so the file
    # holds nothing but the excuse itself.
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
