"""Turns the recorded screen frames into the Remotion project's public/ folder.

    python3 prepare.py <frames dir> <blank device png> <remotion dir>

<frames dir> holds Weft's call logs from frames.lua rendered to .raw files (128 x 64
bytes, one level per pixel; see the README in docs/portfolio-media/index.md). Each level
becomes light with Grey Area's model (grey-area/face/src/light.ts: matron's boot gray
table, contrast 127, glow 0.03), the same greys as the still images.
"""
import shutil
import sys
from pathlib import Path

import numpy as np
from PIL import Image


def srgb(v):
    return 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055


K = (127 / 255) * 2
LUT = np.zeros((16, 3), np.uint8)
for level in range(1, 16):
    LUT[level] = round(srgb(min(1.0, (((level - 1) * 8) / 112 + 0.03) * K)) * 255)

frames, device, remo = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
out = remo / "public" / "frames"
out.mkdir(parents=True, exist_ok=True)
raws = sorted(frames.glob("*.raw"))
for i, f in enumerate(raws, 1):
    levels = np.frombuffer(f.read_bytes(), np.uint8).reshape(64, 128)
    Image.fromarray(LUT[levels]).save(out / f"f{i:04d}.png")
shutil.copy(device, remo / "public" / "device.png")
print(f"{len(raws)} frames")
