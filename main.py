#!/usr/bin/env python3
"""Kitchen Libre: an original inspired-by perfume recipe for one 10 g bottle.

Deterministic, standard library only. Writes the recipe to
/output/entry.txt, falling back to ./output/entry.txt locally.
"""
import os

RECIPE = """Kitchen Libre (original inspired-by, one 10 g bottle)
Weigh on a 0.01 g kitchen scale into a clean spray bottle:
Top: lavender oil 0.30 g, mandarin oil 0.25 g,
blackcurrant absolute 0.10 g, petitgrain oil 0.15 g.
Heart: lavender oil 0.20 g, orange blossom absolute 0.30 g,
jasmine absolute 0.20 g.
Base: musk accord 0.20 g, vanilla absolute 0.10 g,
cedarwood oil 0.10 g, ambergris accord 0.10 g.
Add perfumer's alcohol 8.00 g (total 10.00 g).
Mix: add base, then heart, then top; top up with the alcohol,
cap and shake 30 seconds. Macerate 7 days in a dark cupboard,
shaking once a day, then spray a paper strip to check.
Patch test: dab one drop on the inner elbow, wait 24 hours,
and do not use it if skin itches or reddens.
"""


def main() -> None:
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    for note in ("lavender", "mandarin", "blackcurrant", "petitgrain",
                 "orange blossom", "jasmine", "musk", "vanilla",
                 "cedar", "ambergris"):
        assert note in RECIPE.lower(), note
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(RECIPE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8",
                  newline="\n") as fh:
            fh.write(RECIPE)


if __name__ == "__main__":
    main()
