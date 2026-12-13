#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Writes the excuse — one line, 99 characters, inside the 1-200 gate —
to /output/entry.txt, byte-exact with no trailing newline.

The gag: a goose claiming the driveway as its territory, deadpan,
specific, and absurd — exactly what the judge's brief rewards.
"""

import os
from pathlib import Path

ENTRY = "Sorry I'm late \u2014 a goose declared my driveway its territory, and I had to negotiate a peace treaty."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
