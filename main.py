#!/usr/bin/env python3
"""One Bowl, Five Minutes: Best High-Protein Snack.

Writes one vivid plain-text recipe line (max 180 chars, single line)
for the best 5-minute high-protein snack bowl with everyday ingredients
to entry.txt in the output directory, and prints it. The output
directory defaults to /output and can be overridden with
MAKEFUN_OUTPUT_DIR.
"""
import os
from pathlib import Path

LINE = (
    "Whisk 200g Greek yogurt + cottage cheese, fold in tuna, diced "
    "cucumber, lemon zest, chili crisp & almonds; crown with a jammy "
    "egg + herbs - creamy-crunchy, 42g protein, 5 min."
)


def main() -> None:
    # Guard the bounty format before writing anything.
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 180, f"entry too long: {len(LINE)} > 180"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
