"""The main video's still part: rotere-promo-cover.png's background, shadow and light
(Paper) norns with a blank screen, at 2x (2560 x 1708), same sums as make.py's cover.

    python3 cover_bg.py <blank paper device png> <remotion dir>/public/cover-light.png
"""
import sys

from PIL import Image, ImageFilter

BG = (233, 231, 227)
W, H = 2560, 1708
d = Image.open(sys.argv[1]).convert("RGBA")
k = min(1560 / d.width, 1040 / d.height)
d = d.resize((round(d.width * k), round(d.height * k)), Image.LANCZOS)
x, y = (W - d.width) // 2, (H - d.height) // 2 - 16
blur, offset, alpha = 48, 28, 90
c = Image.new("RGB", (W, H), BG)
pad = blur * 3
sh = Image.new("L", (d.width + 2 * pad, d.height + 2 * pad), 0)
sh.paste(d.split()[3].point(lambda v: v * alpha // 255), (pad, pad))
small = sh.resize((sh.width // 4, sh.height // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(blur / 4))
sh = small.resize(sh.size, Image.BILINEAR)
c.paste((0, 0, 0), (x - pad, y - pad + offset), sh)
c.paste(d, (x, y), d)
c.save(sys.argv[2])
