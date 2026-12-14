import os
from pathlib import Path

TEXT = (
    "Beginner's kitchen-table Coco Mademoiselle copycat (10 ml, no lab): "
    "mix this afternoon, wear tonight. Pipette, glass, coffee filter, "
    "10 ml spray bottle; lychee and white musk are fragrance oils. "
    "Base first—3 drops patchouli, 1 vetiver (both strong), "
    "5 vanilla, 6 white musk. Heart: 5 May rose, 3 jasmine, 3 lychee. "
    "Top last: 6 Sicilian orange, 4 bergamot. "
    "36 drops ≈1.8 ml; stir into 7.7 ml (≈1½ tsp) perfumer's alcohol "
    "or 190-proof Everclear—not vodka—+ 10 drops distilled water = 10 ml. "
    "Chill 1 hour, coffee-filter into bottle, shake, spray; "
    "48-hour rest optional, rounder—no long maceration. "
    "Twist: base-first, chill-filtered, like "
    "cold-brew for perfume. Patch-test; keep from flame, eyes, children. "
    "Sicilian-orange sparkle over May rose settles into warm "
    "patchouli-vanilla-white musk that stays."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
