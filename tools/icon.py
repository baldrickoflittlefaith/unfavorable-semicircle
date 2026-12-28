"""Draws the site's icon: a circle, black on the left and white on the right, with the sign of Sagittarius in the opposite colors.

    python3 tools/icon.py          writes wiki/assets/icon-16.png, -32, -48 and -180

Needs Pillow. The circle has no edge line, so one half disappears on a black or a white ground.
"""
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

OUT = Path(__file__).resolve().parent.parent / "wiki/assets"
SIZES = {16: (1.2, 58), 32: (1.17, 54), 48: (1.17, 49), 180: (1.06, 44)}   # length of the sign and width of its lines: small sizes need a bolder one
FINE = 4096                                                               # drawn this large, then made small


def lines(length, width):
    """The sign as four-cornered areas on a field of 512 by 512: shaft, both sides of the head, crossbar."""
    at = lambda v: 256 + (v - 256) * length
    half = width / 2; slant = half / 2 ** .5; tip, end = at(372), at(136)
    yield [(end - slant, 512 - end - slant), (end + slant, 512 - end + slant), (tip + slant, 512 - tip + slant), (tip - slant, 512 - tip - slant)]
    top = 512 - tip
    yield [(256, top - half), (tip + half, top - half), (tip + half, top + half), (256, top + half)]
    yield [(tip - half, top - half), (tip + half, top - half), (tip + half, 256), (tip - half, 256)]
    right = 256 - slant - 1; left = right - 80 * length; low = at(356)   # the crossbar ends just before the middle
    high = low - (right - left)
    yield [(left - slant, high + slant), (left + slant, high - slant), (right + slant, low - slant), (right - slant, low + slant)]


for size, (length, width) in SIZES.items():
    k = FINE / 512
    sign, circle, right = (Image.new("L", (FINE, FINE)) for _ in range(3))
    for area in lines(length, width):
        ImageDraw.Draw(sign).polygon([(x * k, y * k) for x, y in area], fill=255)
    room = 30 if size == 180 else 2
    ImageDraw.Draw(circle).ellipse([room * k, room * k, (512 - room) * k, (512 - room) * k], fill=255)
    ImageDraw.Draw(right).rectangle([FINE // 2, 0, FINE, FINE], fill=255)
    white = ImageChops.difference(right, sign)
    small = lambda im: im.resize((size, size), Image.BOX if size < 180 else Image.LANCZOS)
    if size == 180:   # a phone's start screen shows no transparency
        icon = small(ImageChops.multiply(white, circle)).convert("RGB")
    else:
        shade = small(ImageChops.multiply(white, circle)); cover = small(circle)
        shade = Image.frombytes("L", shade.size, bytes(min(255, round(255 * s / c)) if c else 0 for s, c in zip(shade.tobytes(), cover.tobytes())))
        icon = Image.merge("LA", (shade, cover))
    icon.save(OUT / f"icon-{size}.png", optimize=True)
