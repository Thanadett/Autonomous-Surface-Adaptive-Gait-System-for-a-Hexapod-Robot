#!/usr/bin/env python3
"""Side-by-side figures from capture_stride_compare.sh: results/figures_stride/compare_<A>_<B>_{top,side}.png.

    python3 scripts/make_stride_figures.py 80 100      (strides in mm; default 50 80)
"""
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT = "results/figures_stride"
STRIDES = sys.argv[1:3] if len(sys.argv) > 2 else ["50", "80"]
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"
BIG, SMALL = ImageFont.truetype(FONT % "-Bold", 34), ImageFont.truetype(FONT % "", 25)
TAGS = [(f"stride{s}", f"stride {s} mm") for s in STRIDES]
W, H = {"top": 700, "side": 820}, {"top": 740, "side": 470}
PAD, HEAD, ROW = 16, 60, 44


def centred(path: str, w: int, h: int) -> Image.Image:
    """Crop w x h around the robot (the orange parts); the same scale in every panel."""
    image = Image.open(path).convert("RGB")
    a = np.asarray(image).astype(int)
    ys, xs = np.nonzero((a[..., 0] - a[..., 2] > 60) & (a[..., 0] > 90))
    cx, cy = (xs.min() + xs.max()) // 2, (ys.min() + ys.max()) // 2 + (25 if h < 500 else 0)
    if xs.min() == 0 or xs.max() == a.shape[1] - 1:
        print("WARNING: robot cut off in", path)
    return image.crop((cx - w // 2, cy - h // 2, cx + w - w // 2, cy + h - h // 2))


data = {tag: json.load(open(os.path.join(OUT, tag + ".json"))) for tag, _ in TAGS}
for view in ("top", "side"):
    w, h = W[view], H[view]
    sheet = Image.new("RGB", (4 * w + 5 * PAD, HEAD + 2 * (ROW + h + PAD)), "white")
    draw = ImageDraw.Draw(sheet)
    for t, (tag, title) in enumerate(TAGS):
        x0 = PAD + t * 2 * (w + PAD)
        draw.text((x0, 12), title, font=BIG, fill="black")
        for r, speed in enumerate(("100", "30")):
            y = HEAD + r * (ROW + h + PAD)
            d = data[tag][speed]
            c = d["coxa_swing_deg"]
            draw.text((x0, y + 6), f"speed {speed}% ({d['speed_mm_s']:.0f} mm/s): coxa swing front {c['front_left']:.0f} deg, "
                                   f"middle {c['middle_left']:.0f} deg", font=SMALL, fill="black")
            for e, end in enumerate("ab"):
                sheet.paste(centred(os.path.join(OUT, f"{tag}_{speed}_{view}_{end}.png"), w, h), (x0 + e * (w + PAD), y + ROW))
    x = PAD * 1.5 + 2 * w + PAD
    draw.line((x, 0, x, sheet.height), fill="black", width=4)
    sheet.save(os.path.join(OUT, f"compare_{STRIDES[0]}_{STRIDES[1]}_{view}.png"))
    print(os.path.join(OUT, f"compare_{STRIDES[0]}_{STRIDES[1]}_{view}.png"), sheet.size)
