#!/usr/bin/env python3
"""One Bowl, Five Minutes: Best High-Protein Snack.

Writes a single vivid recipe line to entry.txt in the output
directory and prints it. The output directory defaults to
/output and can be overridden with MAKEFUN_OUTPUT_DIR.
"""

import os
from pathlib import Path

LINE = (
    "5-min bowl: swirl 200g Greek yogurt + 100g cottage cheese "
    "+ 2 tbsp peanut butter; crown banana coins, icy berries, "
    "honey drizzle, crushed peanuts — creamy-crunchy, ~38g protein."
)

# The bounty caps the entry at one line of at most 180 characters.
assert "\n" not in LINE and len(LINE) <= 180, len(LINE)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
