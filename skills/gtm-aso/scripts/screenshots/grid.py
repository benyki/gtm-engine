#!/usr/bin/env python3
"""A capture with a labelled pixel grid over it, so an agent can read the
boxes of the cards to lift (compose.py --lift x,y,w,h) by looking at it.

    python3 grid.py raw/01.png --output /tmp/01-grid.png [--step 100]

The labels are the capture's own pixels, the ones --lift takes. Needs Pillow.
"""
from __future__ import annotations

import argparse
import sys

try:
    from PIL import Image, ImageDraw
except ImportError:
    sys.exit("Pillow is missing: pip install Pillow")


def main():
    p = argparse.ArgumentParser(description="Overlay a labelled pixel grid on a capture.")
    p.add_argument("capture")
    p.add_argument("--output", required=True)
    p.add_argument("--step", type=int, default=100, help="grid spacing in capture pixels (default 100)")
    a = p.parse_args()
    im = Image.open(a.capture).convert("RGB")
    d = ImageDraw.Draw(im)
    for x in range(0, im.width, a.step):
        d.line([(x, 0), (x, im.height)], fill=(255, 0, 80), width=2)
        for y in range(0, im.height, a.step * 4):
            d.text((x + 4, y + 4), str(x), fill=(255, 0, 80))
    for y in range(0, im.height, a.step):
        d.line([(0, y), (im.width, y)], fill=(255, 0, 80), width=2)
        for x in range(0, im.width, a.step * 4):
            d.text((x + 4, y + 4), str(y), fill=(255, 0, 80))
    im.save(a.output)
    print(f"ok {a.output}")


if __name__ == "__main__":
    main()
