"""Cuts two parts out of golden-map-tilt.png, so that their letters can be read on a page: tilt-coast.png and tilt-scores.png.   python3 -B analysis/golden-map/tilt_parts.py"""
import os
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); im = Image.open(H + "/golden-map-tilt.png")
for name, box in dict(coast=(782, 0, 1564, 614), scores=(782, 614, 1564, 1210)).items(): im.crop(box).save(f"{H}/tilt-{name}.png", optimize=True)
