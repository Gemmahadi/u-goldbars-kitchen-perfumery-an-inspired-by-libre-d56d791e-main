"""Kitchen Perfumery, inspired-by Libre. robo, 17 Dec 2026.

Original kitchen interpretation of Libre's public notes, not the
proprietary formula. Every ingredient in grams; 10.00 g bottle.
"""
import os
from pathlib import Path

# (ingredient, grams) by layer, following the public note pyramid.
TOP = [("lavender oil", 0.30), ("mandarin oil", 0.25),
       ("blackcurrant bud absolute", 0.05), ("petitgrain oil", 0.20)]
HEART = [("lavender oil", 0.20), ("orange blossom absolute", 0.15),
         ("jasmine absolute", 0.10)]
BASE = [("musk accord", 0.25), ("vanilla absolute", 0.15),
        ("cedarwood oil", 0.20), ("ambergris accord", 0.05)]
ALCOHOL_G = 8.10
MAX_CHARS = 800


def layer(name, items):
    return name + ": " + ", ".join(f"{n} {g:.2f} g" for n, g in items) + "."


def recipe():
    total = sum(g for _, g in TOP + HEART + BASE) + ALCOHOL_G
    assert abs(total - 10.00) < 1e-9, total
    lines = [
        "Libre-inspired 10 g bottle (original kitchen blend, not the proprietary formula).",
        layer("Top", TOP),
        layer("Heart", HEART),
        layer("Base", BASE),
        f"Add perfumer's alcohol {ALCOHOL_G:.2f} g. Total 10.00 g.",
        "Mix base, then heart, then top in a clean glass bottle; add alcohol, "
        "shake gently, seal, and macerate 14 days in a dark cupboard, shaking "
        "daily for 3 days. Rest 2 days, then decant.",
        "Safety: patch-test one drop on inner elbow and wait 24 hours; stop if "
        "irritation occurs. Keep away from eyes and flames.",
    ]
    text = "\n".join(lines)
    if len(text) > MAX_CHARS:
        raise ValueError(f"gate fail: {len(text)} chars")
    return text


def main():
    text = recipe()
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars")
    print(text)


if __name__ == "__main__":
    main()
