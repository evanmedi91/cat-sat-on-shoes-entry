"""Warm as Toast — a one-line excuse for being late.

The cat has claimed the shoes by sitting on them; they are hers,
warm as toast, until she chooses to move.
"""

import os
from pathlib import Path

ENTRY = "I was ready on time, but the cat sat on my shoes and legally that makes them hers until she moves."


def main() -> None:
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        destination = Path(output_dir)
        destination.mkdir(parents=True, exist_ok=True)
        (destination / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
