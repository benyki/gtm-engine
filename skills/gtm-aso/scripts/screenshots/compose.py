#!/usr/bin/env python3
"""A store screenshot from a simulator capture, with no image model: a
headline, the phone (a real device frame or a drawn one) with the capture on
its screen, optional cards lifted off the screen, a soft shadow, a faint
pattern. Exact store sizes, no transparency. Needs Pillow (pip install Pillow).

One:
    python3 compose.py --bg "#1F6FEB" --verb "Remember" --desc "every word you look up" \\
        --screenshot raw/01.png --output out/01.png

With a photoreal frame (Koubou's, see ../../references/screenshots.md) and two
lifted cards (x,y,w,h on the capture's own pixels, then :angle:scale):
    python3 compose.py ... --device "iPhone 17 Pro Max - Silver" \\
        --lift 60,1120,560,300 --lift 760,1500,520,260:-6 --pattern grid

A set, from a CSV with columns file,verb,desc,screenshot[,bg][,lift] (paths
relative to the CSV; several lifts separated by ";"):
    python3 compose.py --plan screenshots/plan.csv [same options for the whole set]

Adapted from Adam Lyttle's claude-skill-aso-appstore-screenshots (MIT, see
LICENSE in this folder).
"""
from __future__ import annotations

import argparse
import csv
import glob
import sys
from pathlib import Path

try:
    from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
except ImportError:
    sys.exit("Pillow is missing: pip install Pillow")

SIZES = {  # portrait sizes the stores accept
    "iphone-6.9": (1290, 2796),
    "iphone-6.9-large": (1320, 2868),
    "iphone-6.9-small": (1260, 2736),
    "iphone-6.5": (1242, 2688),
    "play-phone": (1080, 1920),
}
BASE_W = 1290  # type and spacing are set for this width, then scaled

TEXT_TOP, TEXT_W, LINE_GAP, VERB_DESC_GAP = 170, 0.92, 22, 18
VERB_MAX, VERB_MIN, DESC_SIZE = 260, 150, 118
PHONE_W = 0.80     # of the canvas width
BOTTOM = -0.03     # how far a whole phone runs off the bottom edge, of the canvas height

# A drawn phone, as fractions of a real iPhone (393 to 402 pt wide): screen
# corner 55 to 62 pt, Dynamic Island 126 x 37 pt, 11 pt from the top.
RIM, BEZEL, SCREEN_RADIUS = 0.011, 0.026, 0.145
ISLAND = (0.32, 0.094, 0.028)
FRAMES = {  # rim colour, light to dark
    "black": ((92, 92, 98), (34, 34, 38)),
    "natural": ((206, 200, 190), (128, 123, 115)),
    "white": ((242, 242, 244), (190, 190, 196)),
}

PLACEHOLDER = __import__("re").compile(r"<[^<>]{1,80}>")

FONT_CANDIDATES = [
    "~/Library/Fonts/Poppins-ExtraBold.ttf", "/Library/Fonts/Poppins-ExtraBold.ttf",
    "/Library/Fonts/SF-Pro-Display-Black.otf", "/Library/Fonts/SF-Pro-Display-Heavy.otf",
    "/System/Library/Fonts/Supplemental/Arial Black.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
    "C:/Windows/Fonts/ariblk.ttf",
]


# ---------- small helpers ----------

def rgb(h: str) -> tuple[int, int, int]:
    h = h.strip().lstrip("#")
    if len(h) != 6:
        sys.exit(f"Not a #RRGGBB colour: {h}")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def project_fonts(start: Path) -> list[str]:
    """Heavy fonts the project already ships: its brand, before any system font."""
    root = start.resolve()
    for d in [root, *root.parents]:
        if (d / ".git").exists():
            root = d
            break
    heavy = ("black", "extrabold", "extra-bold", "heavy", "ultrabold")
    hits = []
    skip = {"node_modules", ".git", "Pods", "build", "DerivedData", ".expo", "dist", "out"}
    for d, dirs, files in __import__("os").walk(root):
        dirs[:] = [x for x in dirs if x not in skip and not x.startswith(".")]
        for name in files:
            stem, ext = Path(name).stem.lower().replace("_", ""), Path(name).suffix.lower()
            if ext in (".ttf", ".otf") and any(h in stem for h in heavy):
                hits.append(str(Path(d) / name))
        if len(hits) > 20:
            break
    return sorted(hits, key=lambda f: ("black" not in f.lower(), len(f)))


def find_font(given, near: Path):
    if given:
        p = Path(given).expanduser()
        if p.is_file():
            return str(p)
        sys.exit(f"Font not found: {given}")
    for f in project_fonts(near) + [str(Path(c).expanduser()) for c in FONT_CANDIDATES]:
        if Path(f).is_file():
            return f
    sys.exit("No heavy font found. Pass one with --font path/to/font.ttf")


def find_device(name):
    """A Koubou frame by name, from the user's own ~/.koubou/frames."""
    hits = sorted(glob.glob(str(Path("~/.koubou/frames/*/").expanduser() / "*Portrait*.png")))
    exact = [h for h in hits if Path(h).stem.lower() == f"{name} - Portrait".lower()]
    loose = [h for h in hits if name.lower() in Path(h).stem.lower() and "no_island" not in h]
    if exact or loose:
        return (exact or loose)[0]
    sys.exit(f'No Koubou frame matches "{name}". Install them with: pip install koubou && kou setup-frames, '
             "then list them with: kou list-frames")


def soft_shadow(alpha: Image.Image, blur: int, strength: int) -> tuple[Image.Image, int]:
    """A blurred shadow of a shape, padded so the blur isn't cut off at the
    shape's edges. Returns the shadow and the padding to subtract when placing it."""
    pad = blur * 3
    m = Image.new("L", (alpha.width + 2 * pad, alpha.height + 2 * pad), 0)
    m.paste(alpha.point(lambda v: strength if v > 8 else 0), (pad, pad))
    m = m.filter(ImageFilter.GaussianBlur(blur))
    out = Image.new("RGBA", m.size, (0, 0, 0, 0))
    out.putalpha(m)
    return out, pad


def paste(canvas: Image.Image, layer: Image.Image, x: int, y: int) -> None:
    """alpha_composite that accepts a layer partly off the canvas."""
    box = (max(0, x), max(0, y), min(canvas.width, x + layer.width), min(canvas.height, y + layer.height))
    if box[0] >= box[2] or box[1] >= box[3]:
        return
    part = layer.crop((box[0] - x, box[1] - y, box[2] - x, box[3] - y))
    canvas.alpha_composite(part, (box[0], box[1]))


def rounded(img: Image.Image, radius: int) -> Image.Image:
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, img.width - 1, img.height - 1], radius=radius, fill=255)
    out = img.convert("RGBA")
    out.putalpha(ImageChops.multiply(out.getchannel("A"), m))
    return out


# ---------- the device: capture on its screen, at the frame's own scale ----------

def device_from_png(frame_path, shot):
    frame = Image.open(frame_path).convert("RGBA")
    w, h = frame.size
    # The screen is the transparent area around the centre: flood it.
    probe = frame.getchannel("A").point(lambda v: 0 if v < 128 else 255).convert("RGB")
    ImageDraw.floodfill(probe, (w // 2, h // 2), (255, 0, 0))
    screen = probe.split()[0].point(lambda v: 255 if v == 255 else 0)
    screen = ImageChops.subtract(screen, probe.split()[1])  # red only
    box = screen.getbbox()
    if not box:
        sys.exit(f"Couldn't find the screen in {frame_path}: its centre must be transparent")
    sx, sy, ex, ey = box
    sw, sh = ex - sx, ey - sy
    k = max(sw / shot.width, sh / shot.height)
    cap = shot.resize((round(shot.width * k), round(shot.height * k)), Image.LANCZOS)
    cap = cap.crop(((cap.width - sw) // 2, 0, (cap.width - sw) // 2 + sw, sh))
    dev = Image.new("RGBA", frame.size, (0, 0, 0, 0))
    dev.paste(cap, (sx, sy), screen.crop(box))
    dev = Image.alpha_composite(dev, frame)
    return dev, (sx, sy, sw, sh), k


def device_drawn(style, shot, island=True, punch=False):
    sw = shot.width
    sh = shot.height
    w = round(sw / (1 - 2 * (RIM + BEZEL)))
    rim, bezel = max(2, round(w * RIM)), max(3, round(w * BEZEL))
    inset = rim + bezel
    sr = round(sw * SCREEN_RADIUS)
    r = sr + inset
    h = sh + 2 * inset
    btn = max(3, round(w * 0.006))  # how far the buttons stand out
    W = w + 2 * btn
    light, dark = FRAMES[style]
    dev = Image.new("RGBA", (W, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(dev)
    # Buttons first, so the body overlaps their inner edge.
    for x0, y0, y1 in ((0, 0.17, 0.21), (0, 0.25, 0.31), (0, 0.33, 0.39), (W - 2 * btn, 0.24, 0.34)):
        d.rounded_rectangle([x0, round(h * y0), x0 + 2 * btn, round(h * y1)], radius=btn, fill=mix(light, dark, 0.45) + (255,))
    body = Image.new("L", (w, h), 0)
    ImageDraw.Draw(body).rounded_rectangle([0, 0, w - 1, h - 1], radius=r, fill=255)
    grad = Image.new("RGBA", (w, h))
    gd = ImageDraw.Draw(grad)
    for x in range(w):  # light catches both edges, the middle is darker
        t = abs(x / max(1, w - 1) - 0.5) * 2
        gd.line([(x, 0), (x, h)], fill=mix(dark, light, t ** 0.6) + (255,))
    shell = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    shell.paste(grad, (0, 0), body)
    sd = ImageDraw.Draw(shell)
    sd.rounded_rectangle([0, 0, w - 1, h - 1], radius=r, outline=(255, 255, 255, 60), width=max(1, rim // 3))
    sd.rounded_rectangle([rim, rim, w - 1 - rim, h - 1 - rim], radius=r - rim, fill=(6, 6, 8, 255))
    screen = Image.new("L", (w, h), 0)
    ImageDraw.Draw(screen).rounded_rectangle([inset, inset, inset + sw - 1, inset + sh - 1], radius=sr, fill=255)
    shell.putalpha(ImageChops.multiply(shell.getchannel("A"), ImageChops.invert(screen)))
    face = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    face.paste(shot.convert("RGBA"), (inset, inset))
    face.putalpha(screen)
    face = Image.alpha_composite(face, shell)
    if island:
        iw, ih, it = (round(sw * f) for f in ISLAND)
        ix, iy = (w - iw) // 2, inset + it
        fd = ImageDraw.Draw(face)
        fd.rounded_rectangle([ix, iy, ix + iw, iy + ih], radius=ih // 2, fill=(0, 0, 0, 255))
        lens = round(ih * 0.42)
        lx, ly = ix + iw - ih // 2 - lens // 2 - round(ih * 0.15), iy + (ih - lens) // 2
        fd.ellipse([lx, ly, lx + lens, ly + lens], fill=(22, 26, 40, 255))
    if punch:
        lens = round(sw * 0.035)
        lx, ly = (w - lens) // 2, inset + round(sw * 0.03)
        ImageDraw.Draw(face).ellipse([lx, ly, lx + lens, ly + lens], fill=(6, 6, 8, 255))
    dev.alpha_composite(face, (btn, 0))
    return dev, (btn + inset, inset, sw, sh), 1.0


# ---------- lifted cards ----------

def parse_lifts(specs):
    out = []
    for i, s in enumerate(x for x in specs if x and x.strip()):
        parts = s.strip().split(":")
        nums = [v for v in parts[0].replace(",", " ").split() if v]
        if len(nums) != 4:
            sys.exit(f'Bad lift "{s.strip()}": give x,y,w,h (or "x y w h") on the capture, then :angle:scale. '
                     'In a CSV, quote the cell: "116,1110,204,140;920,1124,280,136"')
        x, y, w, h = (int(float(v)) for v in nums)
        angle = float(parts[1]) if len(parts) > 1 and parts[1] else None
        scale = float(parts[2]) if len(parts) > 2 and parts[2] else 1.8
        out.append({"box": (x, y, w, h), "angle": angle, "scale": scale, "i": i})
    return out


def place_lifts(canvas, shot, lifts, cap_to_canvas, dev_box, kc):
    """Cut each card off the capture and hang it off the phone, tilted, lit."""
    W, H = canvas.size
    dx0, dx1 = dev_box[0], dev_box[0] + dev_box[2]
    for n, L in enumerate(lifts):
        x, y, w, h = L["box"]
        card = rounded(shot.crop((x, y, x + w, y + h)), round(min(w, h) * 0.22))
        s = cap_to_canvas["k"] * L["scale"]
        card = card.resize((max(1, round(w * s)), max(1, round(h * s))), Image.LANCZOS)
        cx, cy = cap_to_canvas["xy"](x + w / 2, y + h / 2)
        ox0, _ = cap_to_canvas["xy"](x, y)
        ox1, _ = cap_to_canvas["xy"](x + w, y)
        left = cx < (dx0 + dx1) / 2
        angle = L["angle"] if L["angle"] is not None else (1 if left else -1) * (4.5 + 1.5 * (n % 2))
        card = card.rotate(angle, resample=Image.BICUBIC, expand=True)
        overhang = 0.30 * card.width
        # Hang it past the phone's edge, but keep it over its own place on the
        # screen, so the card isn't seen twice.
        pad = 0.04 * card.width
        if left:
            cx = max(dx0 - overhang + card.width / 2, ox1 + pad - card.width / 2)
        else:
            cx = min(dx1 + overhang - card.width / 2, ox0 - pad + card.width / 2)
        margin = 0.03 * W
        cx = min(max(cx, margin + card.width / 2), W - margin - card.width / 2)
        px, py = round(cx - card.width / 2), round(cy - card.height / 2)
        sh, pad = soft_shadow(card.getchannel("A"), round(46 * kc), 95)
        paste(canvas, sh, px - pad + round((-14 if left else 14) * kc), py - pad + round(34 * kc))
        paste(canvas, card, px, py)


# ---------- text ----------

def wrap(draw, text, font, max_w):
    lines, cur = [], ""
    for w in text.split():
        test = f"{cur} {w}".strip()
        if draw.textlength(test, font=font) <= max_w or not cur:
            cur = test
        else:
            lines.append(cur)
            cur = w
    return lines + ([cur] if cur else [])


def fit(font_path, text, max_w, size_max, size_min):
    probe = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    for size in range(size_max, size_min - 1, -4):
        font = ImageFont.truetype(font_path, size)
        if probe.textlength(text, font=font) <= max_w:
            return font
    return ImageFont.truetype(font_path, size_min)


def text_block(draw, cx, y, text, font, fill, max_w, gap):
    for line in wrap(draw, text, font, max_w):
        box = draw.textbbox((0, 0), line, font=font)
        draw.text((cx, y - box[1]), line, fill=fill, font=font, anchor="mt")
        y += (box[3] - box[1]) + gap
    return y


# ---------- the screenshot ----------

def compose(o, verb, desc, shot_path, out_path, bg, lifts):
    if PLACEHOLDER.search(verb) or PLACEHOLDER.search(desc):
        sys.exit(f"{out_path}: the headline is still a placeholder ({verb} / {desc}): write it first")
    W, H = SIZES[o.size]
    kc = W / BASE_W
    base = rgb(bg)
    canvas = Image.new("RGBA", (W, H), base + (255,))
    if o.pattern == "grid":
        g = ImageDraw.Draw(canvas)
        step, line = round(W / 18), max(2, round(2 * kc))
        tone = mix(base, (255, 255, 255), 0.13) + (255,)
        for x in range(step // 2, W, step):
            g.line([(x, 0), (x, H)], fill=tone, width=line)
        for y in range(step // 2, H, step):
            g.line([(0, y), (W, y)], fill=tone, width=line)
    elif o.pattern == "dots":
        g = ImageDraw.Draw(canvas)
        step, r = round(W / 22), max(2, round(3 * kc))
        tone = mix(base, (255, 255, 255), 0.16) + (255,)
        for x in range(step // 2, W, step):
            for y in range(step // 2, H, step):
                g.ellipse([x - r, y - r, x + r, y + r], fill=tone)

    draw = ImageDraw.Draw(canvas)
    max_w = int(W * TEXT_W)
    fg = rgb(o.fg)
    verb_font = fit(o.font, verb.upper(), max_w, round(VERB_MAX * kc), round(VERB_MIN * kc))
    longest = max(desc.upper().split(), key=len, default="")
    desc_font = fit(o.font, longest, max_w, round(DESC_SIZE * kc), round(DESC_SIZE * kc * 0.5))
    y = text_block(draw, W // 2, round(TEXT_TOP * kc), verb.upper(), verb_font, fg, max_w, round(LINE_GAP * kc))
    y = text_block(draw, W // 2, y + round(VERB_DESC_GAP * kc), desc.upper(), desc_font, fg, max_w, round(LINE_GAP * kc))
    lines = len(wrap(draw, verb.upper(), verb_font, max_w)) + len(wrap(draw, desc.upper(), desc_font, max_w))
    if lines > 4:
        print(f"! {out_path}: the headline takes {lines} lines; 3 read at thumbnail size, shorten it", file=sys.stderr)

    shot = Image.open(shot_path).convert("RGB")
    play = o.size.startswith("play")
    if o.frame_png:
        dev, screen_box, k_shot = device_from_png(o.frame_png, shot)
        sa, ca = screen_box[2] / screen_box[3], shot.width / shot.height
        if abs(sa - ca) / ca > 0.02:
            print(f"! {out_path}: the capture ({shot.width}x{shot.height}) doesn't match this frame's screen; "
                  "pick the frame of the device it was taken on", file=sys.stderr)
    else:
        # Google Play: an Android-style phone, a punch-hole camera, no island.
        dev, screen_box, k_shot = device_drawn(o.frame, shot, island=not (o.no_island or play), punch=play)

    top = y + round(56 * kc)
    scale = W * PHONE_W / dev.width
    if o.fit == "full":
        # Right under the headline, running just off the bottom edge; never
        # wider than 90% of the canvas, so a short headline doesn't blow it up.
        scale = min(max(scale, (H * (1 - BOTTOM) - top) / dev.height), W * 0.9 / dev.width)
    dw, dh = round(dev.width * scale), round(dev.height * scale)
    if dw < W * 0.55:
        print(f"! {out_path}: the headline leaves little room, the phone is small; shorten it or use --fit bleed", file=sys.stderr)
    dev_s = dev.resize((dw, dh), Image.LANCZOS)
    dx = (W - dw) // 2
    dy = top
    sh, pad = soft_shadow(dev_s.getchannel("A"), round(40 * kc), 95)
    paste(canvas, sh, dx - pad, dy - pad + round(30 * kc))
    canvas.alpha_composite(dev_s, (dx, dy))

    if lifts:
        sx, sy = screen_box[0], screen_box[1]
        crop_x = (shot.width * k_shot - screen_box[2]) / 2 if o.frame_png else 0
        to_canvas = {
            "k": k_shot * scale,
            "xy": lambda cx, cy: (dx + (sx + cx * k_shot - crop_x) * scale, dy + (sy + cy * k_shot) * scale),
        }
        place_lifts(canvas, shot, lifts, to_canvas, (dx, dy, dw, dh), kc)

    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    canvas.convert("RGB").save(out_path, "PNG")  # no alpha: both stores reject it
    print(f"ok {out_path} ({W}x{H})")


def main():
    p = argparse.ArgumentParser(description="Compose a store screenshot without an image model.")
    p.add_argument("--plan", help="CSV with file,verb,desc,screenshot[,bg][,lift] per row")
    p.add_argument("--out-dir", help="with --plan: where the files go (default: out/ next to the CSV)")
    p.add_argument("--bg", default="#111111", help="background #RRGGBB (default #111111)")
    p.add_argument("--fg", default="#FFFFFF", help="headline #RRGGBB (default white)")
    p.add_argument("--verb", help="the action, first line: Remember")
    p.add_argument("--desc", help="what the user gets: every word you look up")
    p.add_argument("--screenshot", help="the simulator capture")
    p.add_argument("--output", help="the PNG to write")
    p.add_argument("--size", default="iphone-6.9", choices=sorted(SIZES), help="store size preset")
    p.add_argument("--font", help="a heavy .ttf or .otf (default: the first heavy font found)")
    p.add_argument("--device", help='a Koubou frame by name, e.g. "iPhone 17 Pro Max - Silver" (kou list-frames)')
    p.add_argument("--frame-png", help="any device frame PNG whose screen is transparent")
    p.add_argument("--frame", default="black", choices=sorted(FRAMES), help="the drawn phone's rim, when no PNG frame is given")
    p.add_argument("--no-island", action="store_true", help="drawn phone: skip the island (the capture already has one)")
    p.add_argument("--fit", default="full", choices=["full", "bleed"], help="whole phone (default), or running off the bottom")
    p.add_argument("--pattern", default="none", choices=["none", "grid", "dots"], help="a faint background pattern")
    p.add_argument("--lift", action="append", default=[], help="a card to lift off the screen: x,y,w,h[:angle[:scale]] on the capture")
    o = p.parse_args()

    near = Path(o.plan or o.screenshot or ".").parent
    o.font = find_font(o.font, near)
    if o.device and not o.frame_png:
        o.frame_png = find_device(o.device)
    if o.size.startswith("play") and o.frame_png and "iphone" in Path(o.frame_png).name.lower():
        p.error("Google Play rejects other platforms' devices: no iPhone frame on a play-* size. Drop --device to draw an Android-style phone.")
    print(f"font: {o.font}" + (f"\nframe: {o.frame_png}" if o.frame_png else ""))
    if o.plan:
        plan = Path(o.plan)
        out_dir = Path(o.out_dir) if o.out_dir else plan.parent / "out"
        with plan.open(newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if not (row.get("file") or "").strip():
                    continue
                lifts = parse_lifts((row.get("lift") or "").split(";") + o.lift)
                compose(o, row["verb"], row["desc"], plan.parent / row["screenshot"], out_dir / row["file"], row.get("bg") or o.bg, lifts)
        return
    missing = [n for n in ("verb", "desc", "screenshot", "output") if not getattr(o, n)]
    if missing:
        p.error("without --plan, these are required: " + ", ".join("--" + m.replace("_", "-") for m in missing))
    compose(o, o.verb, o.desc, o.screenshot, o.output, o.bg, parse_lifts(o.lift))


if __name__ == "__main__":
    main()
