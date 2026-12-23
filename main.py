#!/usr/bin/env python3
"""One Egg, One Seriously Upgraded Breakfast.

Writes a single plain-text line (150 characters, limit 180) to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Deterministic, no network, standard library only.
"""

import os
from pathlib import Path

LINE = (
    "Fry one egg in a spoonful of chili crisp until its edges lace, "
    "frizzle and turn amber, yolk still molten — crunchy, garlicky "
    "heat in two minutes flat."
)


def main() -> None:
    # Guard the brief's hard limits before writing anything: one line,
    # at most 180 characters, so a future wording tweak cannot silently
    # produce an ineligible entry.
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 180, f"entry is {len(LINE)} chars, limit is 180"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
