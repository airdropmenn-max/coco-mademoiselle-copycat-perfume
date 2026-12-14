import os
from pathlib import Path

TEXT = (
    "Beginner's kitchen-table Coco Mademoiselle (10 ml, no lab), mixed this "
    "afternoon from essential oils, with lychee and white musk as fragrance "
    "oils. In a small "
    "glass, base first—2 drops patchouli, 1 vetiver (both very strong), "
    "5 vanilla, 7 white musk. Heart: 5 May rose, 3 jasmine, 3 lychee. "
    "Top last: 6 Sicilian orange, "
    "4 bergamot. All 36 drops ≈1.8 ml; stir in 7.7 ml perfumer's alcohol "
    "(or 190-proof Everclear/vodka) + 0.5 ml distilled water = 10 ml. "
    "Cap 48 hours—no long maceration—chill 1 hour, coffee-filter into a "
    "10 ml spray bottle and wear it. My twist: base-first, chill-filtered, like "
    "cold-brew for perfume. Patch-test; keep from flame, eyes and children; "
    "skip irritated skin. Sicilian orange sparkles first, then reverses "
    "into a warm vanilla-patchouli-white musk dry-down."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
