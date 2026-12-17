#!/usr/bin/env python3
"""Midnight Pantry Rescue recipe card, authored fresh for this retry."""

import os
import stat
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CARD = "MIDNIGHT PANTRY RESCUE: CRISPY CHICKPEA & CHILLI GARLIC RICE (1 hungry human, 12 minutes)\n\nYou need: 1 tin chickpeas (240g drained), 150g leftover cooked rice, 2 tbsp oil, 2 garlic cloves sliced, 1 tsp chilli flakes, 1 tsp smoked paprika, 1/2 tsp cumin, 1 tbsp soy sauce, 1 tsp honey, juice of 1/2 lemon, salt, wilting herbs if any.\n\n1. Pat chickpeas very dry; wet ones steam, dry ones crisp. Toss with 1 tbsp oil, paprika, cumin, 1/2 tsp salt.\n2. Fry medium-high 6-7 minutes, shaking rarely, until golden and rattling. Tip onto a plate.\n3. Same pan, remaining oil on low: garlic and chilli, 45 seconds, pale gold never brown.\n4. Add rice, soy, honey. Press flat, leave 2 minutes so the bottom crisps, toss once.\n5. Fold chickpeas back in, squeeze over lemon, add herbs. Salty, sour, warm, crunchy.\n\nPro tip: no chickpeas? Tinned beans or halloumi crisp the same way. No lemon? Vinegar brightens it. Eat from the pan; washing up waits."


def main() -> None:
    if not 600 <= len(CARD) <= 950:
        raise ValueError(f"card must be 600-950 characters, got {len(CARD)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(CARD + "\n")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {target}: {len(CARD)} characters")


if __name__ == "__main__":
    main()
