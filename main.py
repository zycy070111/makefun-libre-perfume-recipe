"""A compact kitchen-table perfume recipe inspired by Libre's public notes."""

import os
import re
from pathlib import Path

# (ingredient, grams) for one 30 g bottle at roughly 15% fragrance load.
INGREDIENTS = [
    ("lavender essential oil", 1.20),
    ("mandarin essential oil", 0.45),
    ("blackcurrant bud absolute", 0.15),
    ("petitgrain essential oil", 0.30),
    ("orange blossom absolute (or neroli oil)", 0.45),
    ("jasmine absolute", 0.30),
    ("white musk fragrance oil", 0.60),
    ("vanilla absolute", 0.60),
    ("cedarwood essential oil", 0.30),
    ("ambroxide (ambergris-style substitute)", 0.15),
    ("perfumer's alcohol", 25.50),
]

RECIPE = """Kitchen Libre (inspired-by, not the proprietary formula) - one 30 g bottle

Top: 1.20 g lavender oil, 0.45 g mandarin oil, 0.15 g blackcurrant bud absolute, 0.30 g petitgrain oil.
Heart: 0.45 g orange blossom absolute (or neroli oil), 0.30 g jasmine absolute; the lavender bridges top and heart, so it is weighed once, above.
Base: 0.60 g white musk fragrance oil, 0.60 g vanilla absolute, 0.30 g cedarwood oil, 0.15 g ambroxide (ambergris-style substitute).
Carrier: 25.50 g perfumer's alcohol.

Method: On a 0.01 g kitchen scale, weigh base, heart, then top ingredients into a clean glass bottle, add the alcohol, cap and swirl until clear; label with the date. Macerate 2-4 weeks in a dark cupboard, shaking gently every few days, then rest 48 hours and decant into a spray bottle, leaving any sediment behind.
Safety: Patch-test a drop on the inner elbow and wait 24 hours before wearing; stop if it irritates, keep away from eyes and flames, and check each supplier's skin-use limits first.
"""


def validate(text: str) -> None:
    total = sum(grams for _, grams in INGREDIENTS)
    assert abs(total - 30.00) < 0.001, total
    for note in ("lavender", "mandarin", "blackcurrant", "petitgrain",
                 "orange blossom", "jasmine", "musk", "vanilla",
                 "cedarwood", "ambroxide", "Patch-test", "Macerate"):
        assert note.lower() in text.lower(), note
    assert len(re.findall(r"\d+\.\d\d g", text)) >= len(INGREDIENTS)
    assert len(text) <= 1400, len(text)


def main() -> None:
    validate(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")
    print(RECIPE)
    print(f"({len(RECIPE)} characters, {sum(g for _, g in INGREDIENTS):.2f} g total)")


if __name__ == "__main__":
    main()
