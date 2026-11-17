#!/usr/bin/env python3
"""Veil cursor sprite generator (2026-11-14).

Builds the chat-shop CURSOR sprites from the owner's REAL decoration art
(public/deco-*.png — extracted from their picker-grid screen recording and
direct uploads). NO AI-generated imagery: every sprite is the owner's own
art, composited onto a crisp classic arrow pointer so the hotspot stays
honest.

Each output is a 48x48 transparent PNG at public/cursors/cr-<id>.png:
  - classic white/black arrow pointer at the top-left (hotspot 2,2)
  - the decoration sprite (alpha-auto-cropped, aspect-true) bottom-right
"""
from PIL import Image, ImageDraw
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "public", "cursors")
os.makedirs(OUT, exist_ok=True)

SIZE = 48
SPRITE_BOX = 33  # sprite fits in this box at the bottom-right corner
SPRITE_OFF = SIZE - SPRITE_BOX - 1  # 1px margin from the edges

# cursor id → (source deco png, optional crop box (l,t,r,b) as fractions
# of the source canvas isolating the strongest single subject, label).
# All real art from the owner's recording/uploads — no AI images.
CURSORS = {
    "lightning": ("deco-lightning.png", (0.08, 0.03, 0.68, 0.62)),  # upper-left bolt
    "wolf": ("deco-wolffull.png", None),
    "blackcat": ("deco-shadowfull.png", (0.18, 0.42, 0.78, 0.95)),  # the sitting cat
    "stars": ("deco-stars.png", None),  # the full star cloud reads as a trail
    "potion": ("deco-potion.png", None),
    "clover": ("deco-clover.png", (0.10, 0.05, 0.50, 0.45)),  # the large clover
    "snowglobe": ("deco-snowglobe.png", None),
    "santa": ("deco-santa.png", None),  # red/white hat — reads at any size
    "arch": ("deco-arch.png", None),  # rainbow arc
    "batring": ("deco-batring.png", None),  # gold arc + bat emblem
    "catears": ("deco-cat-ears.png", None),  # the owner's own upload
    "fur": ("deco-fur.png", None),  # white fluffy halo
    "wreath": ("deco-wreath.png", None),  # green laurel ring
    "sprout": ("deco-sproutfull.png", None),
}


def arrow(draw: ImageDraw.ImageDraw) -> None:
    """The classic pointer: white fill, near-black outline, tip at (2,2)."""
    pts = [(2, 2), (2, 17), (6.5, 12.5), (9.5, 18), (12, 16.7), (9.2, 11.2), (14, 11.2)]
    # outline first (slightly fat), then fill on top → crisp 1px edge
    draw.polygon([(x + 0.5, y + 0.5) for x, y in pts], fill=(10, 10, 12, 255))
    draw.polygon(pts, fill=(255, 255, 255, 255))
    # thin shadow under the arrow so it reads on light backgrounds too
    draw.line([(3.5, 3.5), (3.5, 16)], fill=(0, 0, 0, 60), width=1)


def sprite_img(name: str, crop: tuple[float, float, float, float] | None) -> Image.Image:
    src = Image.open(os.path.join(ROOT, "public", name)).convert("RGBA")
    if crop is not None:
        w, h = src.size
        l, t, r, b = crop
        src = src.crop((int(w * l), int(h * t), int(w * r), int(h * b)))
    bbox = src.getchannel("A").getbbox()
    if bbox:
        src = src.crop(bbox)
    src.thumbnail((SPRITE_BOX, SPRITE_BOX), Image.LANCZOS)
    return src


for cid, (fname, crop) in CURSORS.items():
    canvas = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    arrow(ImageDraw.Draw(canvas))
    sp = sprite_img(fname, crop)
    # center the (possibly non-square) sprite inside the bottom-right box
    px = SPRITE_OFF + (SPRITE_BOX - sp.width) // 2
    py = SPRITE_OFF + (SPRITE_BOX - sp.height) // 2
    canvas.alpha_composite(sp, (px, py))
    out = os.path.join(OUT, f"cr-{cid}.png")
    canvas.save(out, optimize=True)
    print(f"cr-{cid}.png  <- {fname}  ({os.path.getsize(out)} bytes)")

print(f"\n{len(CURSORS)} cursors → {OUT}")
