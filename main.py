#!/usr/bin/env python3
"""Write one system-prompt line for AI coding agents to /output/entry.txt.

Deterministic: the same fixed sentence is written on every run, with no
input, no randomness, no network access and no timestamps.
"""

import os
import sys

ENTRY = (
    "Never call a library function you have not verified in the installed "
    "docs or source; if you cannot find it there, stop and say so instead "
    "of inventing the call."
)


def output_path() -> str:
    """Sandbox path first, local fallback second; content is identical."""
    preferred = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        parent = os.path.dirname(preferred) or "."
        os.makedirs(parent, exist_ok=True)
        return preferred
    except OSError:
        return os.path.join(os.getcwd(), "output", "entry.txt")


def main() -> int:
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
