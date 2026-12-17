"""Kitchen Perfumery, inspired-by Libre — second pass, robo, 17 Dec 2026.

An original kitchen interpretation of Libre's public note pyramid,
not the proprietary formula. Every ingredient weighed in grams for
one 10.00 g bottle; lavender appears in top and heart, as published.
"""
import os
from pathlib import Path

LIMIT = 800
ALCOHOL_G = 8.10
LAYERS = (
    ("Top", (("lavender oil", 0.30), ("mandarin oil", 0.25),
             ("blackcurrant bud absolute", 0.05), ("petitgrain oil", 0.20))),
    ("Heart", (("lavender oil", 0.20), ("orange blossom absolute", 0.15),
               ("jasmine absolute", 0.10))),
    ("Base", (("musk accord", 0.25), ("vanilla absolute", 0.15),
              ("cedarwood oil", 0.20), ("ambergris accord", 0.05))),
)


def render_layer(name, items):
    weighed = ", ".join(f"{item} {grams:.2f} g" for item, grams in items)
    return f"{name}: {weighed}."


def recipe() -> str:
    concentrate = sum(g for _, items in LAYERS for _, g in items)
    total = concentrate + ALCOHOL_G
    if abs(total - 10.00) > 1e-9:
        raise ValueError(f"bottle must total 10.00 g, got {total:.2f} g")
    lines = [
        "Libre-inspired 10 g bottle (original kitchen blend, not the proprietary formula).",
        *[render_layer(name, items) for name, items in LAYERS],
        f"Add perfumer's alcohol {ALCOHOL_G:.2f} g. Total 10.00 g.",
        "Mix base, then heart, then top in a clean glass bottle; add alcohol, "
        "shake gently, seal, and macerate 14 days in a dark cupboard, shaking "
        "daily for 3 days. Rest 2 days, then decant.",
        "Safety: patch-test one drop on inner elbow and wait 24 hours; stop if "
        "irritation occurs. Keep away from eyes and flames.",
    ]
    text = "\n".join(lines)
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit {LIMIT}")
    if text.count("lavender oil") != 2:
        raise ValueError("lavender must appear in both top and heart")
    return text


def emit(text: str) -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars")
    print(text)


if __name__ == "__main__":
    emit(recipe())
