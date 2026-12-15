"""Builds rotere's portfolio image pack from the screen captures.

    python3 make.py <captures dir> <hi-res captures dir> <out dir>

<captures dir> holds what shoot.mjs wrote at deviceScaleFactor 3 (both themes),
<hi-res dir> the black-theme device at deviceScaleFactor 6. Every screen pixel is
scaled up whole (nearest neighbour), so the 128 x 64 screen stays pixel-exact.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

CAP, HI, OUT = (Path(a) for a in sys.argv[1:4])
OUT.mkdir(parents=True, exist_ok=True)
SLUG = "rotere"
BLACK = (0, 0, 0)
PROMO_BG = (233, 231, 227)  # one flat warm grey behind all three promo images
THEME_BG = {"black": (5, 5, 6), "paper": (229, 228, 226)}  # Grey Area's --page-bg per theme
SHOTS = {
    "empty": "001-empty", "main": "002-main", "k1-held": "003-k1-held",
    "square-closed": "004-square-closed", "square": "005-square", "square-open": "006-square-open",
    "octagon": "007-octagon-full-backwards", "triangle": "008-triangle-low-gravity",
}
made = []


def screen(key):
    raw = (CAP / f"{SHOTS[key]}-black-screen.rgba").read_bytes()
    return Image.fromarray(np.frombuffer(raw, np.uint8).reshape(64, 128, 4)).convert("RGB")


def up(img, k):
    return img.resize((img.width * k, img.height * k), Image.NEAREST)


def save(img, name):
    img.save(OUT / name)
    made.append((name, img.size))


def on_black(key, w, h, k):
    """the screen at k x, centred on the screen's own black"""
    s = up(screen(key), k)
    c = Image.new("RGB", (w, h), BLACK)
    c.paste(s, ((w - s.width) // 2, (h - s.height) // 2))
    return c


def device(key, theme, hi=False):
    d = HI if hi else CAP
    return Image.open(d / f"{SHOTS[key]}-{theme}-device.png").convert("RGBA")


def fit(img, w, h):
    k = min(w / img.width, h / img.height)
    return img.resize((round(img.width * k), round(img.height * k)), Image.LANCZOS)


def shadow_paste(canvas, obj, x, y, blur=48, offset=24, alpha=70):
    """paste obj with a soft drop shadow made from its own outline"""
    a = obj.split()[3] if obj.mode == "RGBA" else Image.new("L", obj.size, 255)
    pad = blur * 3
    sh = Image.new("L", (obj.width + 2 * pad, obj.height + 2 * pad), 0)
    sh.paste(a.point(lambda v: v * alpha // 255), (pad, pad))
    small = sh.resize((sh.width // 4, sh.height // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(blur / 4))
    sh = small.resize(sh.size, Image.BILINEAR)
    canvas.paste((0, 0, 0), (x - pad, y - pad + offset), sh)
    if obj.mode == "RGBA":
        canvas.paste(obj, (x, y), obj)
    else:
        canvas.paste(obj, (x, y))


def rounded(img, r):
    m = Image.new("L", img.size, 0)
    from PIL import ImageDraw
    ImageDraw.Draw(m).rounded_rectangle((0, 0, img.width - 1, img.height - 1), r, fill=255)
    out = img.convert("RGBA")
    out.putalpha(m)
    return out


# 1. full views: 1440 x 900 at 2x, the screen at 22x on its own black
for key in ("main", "k1-held", "octagon", "triangle"):
    save(on_black(key, 2880, 1800, 22), f"{SLUG}-full-{key}.png")

# screen states, tight: the whole screen at 10x (1280 x 640), nothing round it
for key in SHOTS:
    save(up(screen(key), 10), f"{SLUG}-screen-{key}.png")

# whole norns in Grey Area, transparent round it, light (paper) and dark (black) themes
for theme, suffix in (("paper", ""), ("black", "-dark")):
    save(device("main", theme), f"{SLUG}-device-main{suffix}.png")

# 2. elements: tight crops in screen pixels (x0, y0, x1, y1), 2 px of the screen's black
# round each, at 16x
ELEMENTS = {
    "spin": ("main", (3, 2, 30, 9)),
    "spin-reverse": ("octagon", (3, 2, 30, 9)),
    "gravity": ("main", (94, 2, 125, 9)),
    "mass": ("main", (94, 55, 125, 62)),
    "k1-layer": ("square-closed", (3, 47, 40, 62)),
    "tombola": ("main", (35, 8, 93, 60)),
    "hits": ("octagon", (35, 36, 93, 63)),
    "empty": ("empty", (36, 5, 92, 63)),
}
for name, (key, (x0, y0, x1, y1)) in ELEMENTS.items():
    s = screen(key)
    pad = 2
    box = Image.new("RGB", (x1 - x0 + 2 * pad, y1 - y0 + 2 * pad), BLACK)
    box.paste(s.crop((x0, y0, x1, y1)), (pad, pad))
    save(up(box, 16), f"{SLUG}-element-{name}.png")

# 3. state: twisting the walls open (K1 + E3), before and after, at the Figure size
save(on_black("square-closed", 1280, 800, 10), f"{SLUG}-state-open-before.png")
save(on_black("square-open", 1280, 800, 10), f"{SLUG}-state-open-after.png")

# 4. slot sizes (2x)
save(on_black("main", 1280, 854, 10), f"{SLUG}-cover-main.png")  # hexagon centred, survives a square crop
save(on_black("k1-held", 1280, 800, 10), f"{SLUG}-figure-k1-held.png")
for theme, suffix in (("paper", ""), ("black", "-dark")):
    c = Image.new("RGB", (1920, 1200), THEME_BG[theme])
    d = fit(device("main", theme), 1600, 1048)
    c.paste(d, ((1920 - d.width) // 2, (1200 - d.height) // 2), d)
    save(c, f"{SLUG}-wide-device{suffix}.png")

# 5. promo: one flat warm grey, soft shadows, no text
# hero: the whole norns, dark, centred (Full)
c = Image.new("RGB", (2880, 1800), PROMO_BG)
d = fit(device("octagon", "black", hi=True), 2160, 1416)
shadow_paste(c, d, (2880 - d.width) // 2, (1800 - d.height) // 2 - 20, blur=60, offset=36, alpha=90)
save(c, f"{SLUG}-promo-hero.png")
# the same, smaller, for the Cover (stays whole in a centred square crop)
c = Image.new("RGB", (1280, 854), PROMO_BG)
d = fit(device("octagon", "black", hi=True), 780, 520)
shadow_paste(c, d, (1280 - d.width) // 2, (854 - d.height) // 2 - 8, blur=24, offset=14, alpha=90)
save(c, f"{SLUG}-promo-cover.png")
# close-up: the screen end of the device, big, running off the right of the frame (Wide)
hi = device("octagon", "black", hi=True)
crop = hi.crop((0, 1300, 3000, hi.height))  # the glass, the body's lower-left corner and edges
c = Image.new("RGB", (1920, 1200), PROMO_BG)
d = crop.resize((round(crop.width * 0.62), round(crop.height * 0.62)), Image.LANCZOS)
shadow_paste(c, d, 200, (1200 - d.height) // 2 - 16, blur=48, offset=28, alpha=90)
save(c, f"{SLUG}-promo-detail.png")
# the four shapes as tiles in a row: triangle, square, hexagon, octagon (Wide)
c = Image.new("RGB", (1920, 1200), PROMO_BG)
tiles = ["triangle", "square", "main", "octagon"]
gap = 48
pos = [(0, 0), (1, 0), (0, 1), (1, 1)]
for i, key in enumerate(tiles):
    glass = Image.new("RGB", (128 + 12, 64 + 12), BLACK)  # 6 px of glass round the screen
    glass.paste(screen(key), (6, 6))
    t = rounded(up(glass, 5), 20)
    col, row = pos[i]
    x = (1920 - 2 * t.width - gap) // 2 + col * (t.width + gap)
    y = (1200 - 2 * t.height - gap) // 2 + row * (t.height + gap)
    shadow_paste(c, t, x, y, blur=32, offset=18, alpha=80)
save(c, f"{SLUG}-promo-shapes.png")

for n, (w, h) in made:
    print(f"{n}\t{w}x{h}")
