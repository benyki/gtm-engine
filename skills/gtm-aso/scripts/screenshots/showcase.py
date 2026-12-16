#!/usr/bin/env python3
"""A side-by-side preview of finished screenshots, to show before uploading.

    python3 showcase.py --screenshots out/01.png out/02.png out/03.png --output out/showcase.png

Adapted from Adam Lyttle's claude-skill-aso-appstore-screenshots (MIT, see
LICENSE in this folder). Needs Pillow.
"""
from __future__ import annotations

import argparse
import sys

try:
    from PIL import Image
except ImportError:
    sys.exit("Pillow is missing: pip install Pillow")

PADDING, GAP, HEIGHT = 60, 40, 800


def main():
    p = argparse.ArgumentParser(description="Preview screenshots side by side.")
    p.add_argument("--screenshots", nargs="+", required=True, help="finished screenshots, in store order")
    p.add_argument("--output", required=True, help="the PNG to write")
    p.add_argument("--bg", default="#FFFFFF", help="background #RRGGBB (default white)")
    a = p.parse_args()

    shots = []
    for path in a.screenshots:
        img = Image.open(path).convert("RGB")
        shots.append(img.resize((round(img.width * HEIGHT / img.height), HEIGHT), Image.LANCZOS))
    w = sum(s.width for s in shots) + GAP * (len(shots) - 1) + 2 * PADDING
    h = HEIGHT + 2 * PADDING
    bg = tuple(int(a.bg.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
    canvas = Image.new("RGB", (w, h), bg)
    x = PADDING
    for s in shots:
        canvas.paste(s, (x, PADDING))
        x += s.width + GAP
    canvas.save(a.output, "PNG")
    print(f"ok {a.output} ({w}x{h})")


if __name__ == "__main__":
    main()
