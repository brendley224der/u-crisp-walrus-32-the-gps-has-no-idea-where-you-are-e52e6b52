#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry (program/v1).

Writes exactly one line of GPS dialogue to /output/entry.txt.
Pure Python standard library only; deterministic (same bytes every run).
"""

import os
from pathlib import Path

LINE = (
    "Turn left in 200 metres. "
    "I have no idea where we are, but I have never sounded more sure of anything."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
