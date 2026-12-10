#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe (Akun 1 / @joyboy1).

Writes one short DIY recipe that recreates the Dior Sauvage scent at
home from its public notes to /output/entry.txt.
"""

import os

RECIPE = (
    "Sauvage at Home \u2014 20 ml EDP, 15% (inspired-by formula, not Dior's).\n"
    "\n"
    "Concentrate (3 ml): top \u2014 Calabrian bergamot oil, 14 drops; heart \u2014 "
    "lavender oil, 10 drops, Sichuan pepper oil, 4 drops, star anise oil, "
    "3 drops; base \u2014 ambroxan 10% solution, 10 drops, vanilla absolute, "
    "6 drops.\n"
    "\n"
    "Mix in a 30 ml amber glass bottle in the order top, heart, base, "
    "swirling after each. Macerate the concentrate 4 weeks in a cool dark "
    "place, shaking daily the first week. Add 17 ml perfumer's alcohol "
    "(96%), rest 1 more week, then chill, filter and bottle. Final: 20 ml "
    "at 15%.\n"
    "\n"
    "Safety: patch-test one diluted drop on the inner arm and wait 24 h. "
    "Alcohol is flammable \u2014 no flames, mix with ventilation. Keep out of "
    "eyes and sunlight on freshly sprayed skin (bergamot is phototoxic). "
    "Store cool, dark, upright, away from children."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
