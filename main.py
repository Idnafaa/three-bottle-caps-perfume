"""Write the Three Bottle Caps perfume recipe to entry.txt.

An original inspired-by blend built from Coco Mademoiselle's public
notes, sized for one 10 ml roller bottle a beginner can mix at home.
"""

import os

LINES = [
    "Three Bottle Caps - a Coco Mademoiselle-inspired roller "
    "(my own blend, not Chanel's formula)",
    "",
    "Need: 10 ml roller bottle, 8.5 ml jojoba oil, 3 bottle caps, "
    "and the skin-safe oils below.",
    "Cap 1 (top): 8 drops Sicilian orange + 5 bergamot (FCF).",
    "Cap 2 (heart): 5 May rose + 3 jasmine + 3 lychee fragrance oil.",
    "Cap 3 (base): 2 patchouli + 1 vetiver + 2 vanilla + 1 white "
    "musk fragrance oil.",
    "Sniff each cap: bright, floral-fruity, warm-earthy. Pour "
    "base, then heart, then top into the roller, add jojoba, cap "
    "and roll in your palms 30 seconds.",
    "Rest overnight in a dark drawer - no long maceration - then "
    "test on one wrist.",
    "Fix it: too earthy, +2 orange; too sweet, +1 bergamot; too "
    "sharp, +1 vanilla. Patch-test first, keep away from eyes, "
    "and follow each oil supplier's skin limit.",
]

RECIPE = "\n".join(LINES) + "\n"


def output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main():
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
