"""Render the Horizon wallpaper. Requires Pillow and NumPy."""
from pathlib import Path
from random import Random

import numpy as np
from PIL import Image, ImageDraw

WIDTH, HEIGHT = 1440, 1000
x, y = np.meshgrid(np.linspace(0, 1, WIDTH), np.linspace(0, 1, HEIGHT))
rgb = np.zeros((HEIGHT, WIDTH, 3), dtype=np.float32)


def glaze(color, opacity):
    """Composite a colored light field onto the RGB canvas."""
    alpha = np.clip(opacity, 0, 1)[..., None]
    rgb[:] = rgb * (1 - alpha) + np.array(color) * alpha


def halo(cx, cy, rx, ry):
    return np.exp(-(((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2))


rgb[:] = (91, 189, 235)
glaze((237, 254, 255), .92 * halo(.57, .05, .57, .65))
glaze((248, 255, 232), .85 * halo(.70, .20, .17, .21))
glaze((0, 109, 182), .76 * halo(.95, .67, .38, .46))
glaze((18, 165, 181), .87 * halo(.28, .91, .67, .25))
glaze((216, 248, 104), .81 * halo(.0, 1.03, .62, .24))

# Thin caustic highlights and a succession of refracting waterlines.
for index, (level, color) in enumerate([
    (.69, (161, 244, 255)), (.77, (44, 186, 210)), (.82, (192, 255, 232)),
    (.90, (51, 211, 184)), (.97, (204, 252, 139)), (1.04, (182, 230, 92)),
]):
    center = level - (.22 + index * .008) * (x - .18) ** 2
    center += .035 * np.sin(x * 5.8 + index * .54)
    distance = y - center
    glaze(color, .44 * np.exp(-(distance / .028) ** 2))
    glaze((232, 255, 255), .52 * np.exp(-((distance + .013) / .0019) ** 2))
    glaze((16, 110, 159), .15 * np.exp(-((distance - .020) / .004) ** 2))

rng = np.random.default_rng(28)
rgb += rng.normal(0, .6, (HEIGHT, WIDTH, 1))
base = Image.fromarray(np.clip(rgb, 0, 255).astype("uint8")).convert("RGBA")
reflection = Image.new("RGBA", base.size)
draw = ImageDraw.Draw(reflection)
random = Random(140)
for cx, cy, radius in [(1240, 360, 98), (1348, 509, 47), (179, 630, 54),
                       (112, 532, 24), (1130, 440, 27), (1411, 321, 28)]:
    for inset, alpha in [(0, 115), (2, 46), (4, 22)]:
        r = radius - inset
        draw.ellipse((cx-r, cy-r, cx+r, cy+r), outline=(231, 255, 255, alpha), width=2)
    r = radius - 7
    draw.arc((cx-r, cy-r, cx+r, cy+r), 205, 269, fill=(252, 255, 252, 155), width=4)
    draw.arc((cx-r, cy-r, cx+r, cy+r), 34, 91, fill=(163, 251, 224, 125), width=3)
for _ in range(160):
    px = random.randrange(WIDTH)
    py = random.randrange(415, HEIGHT)
    radius = random.choice([1, 1, 1, 2, 3])
    draw.ellipse((px, py, px + radius, py + radius), fill=(225, 255, 255, random.randrange(25, 115)))
target = Path(__file__).resolve().parents[2] / "themes" / "frutiger-horizon.webp"
Image.alpha_composite(base, reflection).convert("RGB").save(target, quality=87, method=6)
