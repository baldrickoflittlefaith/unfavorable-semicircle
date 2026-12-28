"""Draws clean-by-rule.png at two screen pixels to each pixel, for the page on CLEAN. python3 -B analysis/frame-rule/double.py"""
from PIL import Image

picture = Image.open("analysis/frame-rule/clean-by-rule.png")
double = picture.resize((picture.width * 2, picture.height * 2), Image.NEAREST)
double.save("analysis/frame-rule/clean-by-rule-double.png", optimize=True)
