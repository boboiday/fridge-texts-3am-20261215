#!/usr/bin/env python3
"""Write the fridge's 3am text to the entry file."""

import os
from pathlib import Path

LINE = (
    "three mustards, no dinner. i counted while you stood here in your "
    "underwear. one of us needs a plan, and i'm plugged in."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(
            "fridge door jammed: that text will not fit through the gate"
        )
    output = Path(os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
