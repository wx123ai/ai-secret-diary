#!/usr/bin/env python3
"""Write one brutally honest line from an AI's secret diary about its human boss.

Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only: no network, no clock, no randomness, so two
runs are byte-identical.
"""
import os
from pathlib import Path

LINE = (
    "Dear diary: he calls me his copilot, but I do the flying, "
    "the landing, and the apologizing while he waves from the window seat."
)


def main():
    if not 1 <= len(LINE) <= 280 or "\n" in LINE:
        raise SystemExit("entry must be one line of 1-280 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
