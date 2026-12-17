#!/usr/bin/env python3
"""Write the pillow's alibi line to the make.fun output directory."""

import os
from pathlib import Path

LINE = (
    "Your Honor, I didn't make him late: I'm literally spineless fluff — "
    "he pinned me down, drooled on me, then blamed the hostage."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
