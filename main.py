"""The Houseplant's Long Memory — one polite, cutting line.

The note a neglected houseplant leaves for the person who forgot to
water it. Written to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
"""

import os
from pathlib import Path

ENTRY = (
    "No need to apologize; I keep the dates for both of us — last watered "
    "Tuesday, soil like toast by Friday, and I remember every time you "
    "walked past carrying a full glass."
)
LIMIT = 200


def run() -> Path:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(run())
