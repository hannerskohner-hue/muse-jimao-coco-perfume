"""Write the Sunlit Ribbon perfume recipe to entry.txt."""

import os

TEXT = (
    "Sunlit Ribbon (an original inspired-by blend, not the commercial formula). "
    "In a clean 30 ml spray bottle put 24 ml perfumer's alcohol or high-proof vodka. "
    "Base first: 4 drops patchouli, 2 vetiver, 3 vanilla oleoresin, 2 white-musk fragrance oil. "
    "Heart: 5 rose oil, 4 jasmine oil, 2 lychee fragrance oil. "
    "Top: 8 Sicilian orange, 6 bergaptene-free bergamot. "
    "Swirl gently, rest 48 hours in the dark, then shake daily for 2 weeks. "
    "Chill overnight, pass through a coffee filter back into the bottle, and top up with alcohol. "
    "Mist pulse points lightly. Patch-test first, keep off broken skin and away from eyes and flames, "
    "and do not sunbathe on sprayed skin. Bright citrus first, a rosy lychee heart, "
    "then a soft patchouli-vanilla musk trail."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
