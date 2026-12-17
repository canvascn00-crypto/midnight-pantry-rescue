#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards — write the recipe card to /output/entry.txt.

Deterministic, standard-library only, no network access. The card is
multi-line UTF-8 text within the 600-950 character guideline and the
strict 1000-character cap.
"""

import os
from pathlib import Path

CARD = """MIDNIGHT PEANUT-CHILI NOODLES (1 bowl, 8 minutes)
Salty, sour, hot and silky - for a bare fridge and a stocked cupboard.
NEED: 90g spaghetti or 1 ramen brick (85g); 80g frozen peas.
SAUCE: 2 tbsp (32g) peanut butter, 1 tbsp soy sauce, 1 tbsp rice vinegar, 1 tsp sugar, 2 tsp chili crisp, 1 small garlic clove, grated.
1. Boil noodles in well-salted water until just tender. Add peas for the last 60 seconds.
2. Meanwhile whisk sauce in your eating bowl with 3 tbsp hot noodle water until glossy.
3. Drain noodles, saving a mug of water. Tip noodles and peas straight into the bowl.
4. Toss 30 seconds, adding noodle water 1 tbsp at a time until sauce coats like double cream.
PRO TIP: Never drop dry noodles into thick peanut butter - it seizes into clumps. Loosening the sauce first, in the warm bowl, makes it silky.
SWAP: Any vinegar works; no chili crisp, use 1/2 tsp chili flakes plus 1 tsp oil."""


def main() -> None:
    text = CARD + "\n"
    assert 600 <= len(text) <= 950, len(text)
    assert text.strip()
    # Card structure guard: title, ingredients, steps and pro tip present.
    for marker in ("NEED:", "SAUCE:", "1.", "4.", "PRO TIP:"):
        assert marker in CARD, marker
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
