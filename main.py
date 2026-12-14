"""Data-table recipe renderer: layers of (name, drops) -> entry text.
Coordinator revision: safety notes (patch test, supplier limits) stay in
the output even though they cost characters — a recipe people can follow.

Architecture: the formula is a table, not a blob of prose. The renderer
checks the drop total and the final dilution before writing the recipe,
so the numbers in the text can never drift apart.
"""

import os
from pathlib import Path

# (layer, [(ingredient, drops), ...]) in mixing order: base, heart, top.
LAYERS = [
    ("base", [("patchouli", 3), ("vetiver", 2), ("vanilla", 2),
              ("white-musk fragrance oil", 2)]),
    ("heart", [("May rose", 5), ("jasmine", 4),
               ("lychee fragrance oil", 2)]),
    ("top", [("Sicilian orange", 6),
             ("bergapten-free (FCF) bergamot", 4)]),
]

BOTTLE_ML = 10.0
DROPS_PER_ML = 20.0  # standard dropper approximation


def render() -> str:
    total_drops = sum(d for _, items in LAYERS for _, d in items)
    oil_ml = total_drops / DROPS_PER_ML
    alcohol_ml = BOTTLE_ML - oil_ml
    dilution = oil_ml / BOTTLE_ML * 100
    assert total_drops == 30, total_drops
    assert 10 <= dilution <= 20, dilution  # eau de parfum strength, skin-safe

    def fmt(layer: str) -> str:
        items = dict(LAYERS)[layer]
        return ", ".join(f"{name} {drops}" for name, drops in items)

    lines = [
        "Citrus Rose at Dawn (original inspired-by blend, 10 ml)",
        "Need: 10 ml spray bottle, perfumer's alcohol, skin-safe "
        "essential/fragrance oils, dropper. All amounts are drops.",
        f"1) Base first, in the bottle: {fmt('base')}.",
        f"2) Heart: {fmt('heart')} - lychee bridges citrus into rose.",
        f"3) Top: {fmt('top')}. Total {total_drops} drops "
        f"(~{oil_ml:.1f} ml, {dilution:.0f}%).",
        f"4) Top up to 10 ml with perfumer's alcohol (~{alcohol_ml:.1f} ml), "
        "cap, shake 30 seconds.",
        "5) Rest dark 48 hours, shaking daily. Patch-test; keep off eyes "
        "and broken skin; follow each supplier's skin-use limits.",
        "Sparkling orange-bergamot, a rose-jasmine-lychee heart, then "
        "patchouli, vetiver, vanilla and white musk close to the skin.",
    ]
    text = "\n".join(lines) + "\n"
    assert 1 <= len(text) <= 800, len(text)
    return text


def main() -> None:
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
