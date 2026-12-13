#!/usr/bin/env python3
"""Write the one-line Bitcoin forecast entry."""

import os
from pathlib import Path

LINE = (
    "Bitcoin will be $50,850 on Friday 18 December because dealer hedging "
    "into that morning's options expiry should pull spot toward max pain "
    "above the market."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
