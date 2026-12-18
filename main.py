"""Writes an inspired-by Black Opium DIY perfume recipe to /output/entry.txt."""

import os

RECIPE = """Black Opium inspired, 30 g batch at 15%

Concentrate 4.50 g
Vanillin (vanilla) 0.90 g
Coffee absolute (black coffee) 0.80 g
Hexyl acetate (pear) 0.60 g
Patchouli essential oil 0.55 g
Virginia cedarwood essential oil 0.50 g
Jasmine absolute 0.45 g
Orange flower absolute (orange blossom) 0.40 g
Pink pepper essential oil 0.30 g
SDA 40B alcohol 25.50 g

Steps
1. Weigh the eight concentrates into a 50 ml glass beaker on a 0.01 g scale.
2. Swirl until the vanillin dissolves and the mix runs clear.
3. Add the SDA 40B, cap, swirl one minute. Never shake hard.
4. Rest 48 h dark, chill 2 h, filter through a coffee filter into an amber sprayer.

Maceration: 3 weeks in the dark, swirling weekly. Cure 2 more weeks sealed. Ready at 6 weeks, sharp before that. Use within 12 months.

Patch test: one drop inner forearm, 24 h, stop if red or itchy. Avoid broken skin, eyes, pregnancy. Flammable, keep cool and away from children."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
