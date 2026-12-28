"""Figures from the scans. python3 analysis/under-black/figure.py SCANFOLDER REMAKEFOLDER PLANT.npz     writes planted.png and rapid.png beside this file; from the project folder"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure as M
from table import rows, load, here
from draw import find, tint, UN, OV
F = ImageFont.load_default(size=16); FG = (225, 225, 225); BG = (12, 12, 12); z = np.load(sys.argv[3])
W = Image.new("RGB", (5 * 236 + 8, 2 * 0 + 262 + 384), BG); d = ImageDraw.Draw(W); big = lambda a, w, h: Image.fromarray(a).resize((w, h), Image.NEAREST)
for j, (k, t) in enumerate((("P", "planted in every frame"), ("in0", "found: nothing planted"), ("in1", "1 level under black"), ("in2", "2 levels"), ("in8", "8 levels"))):
    x = z[k].astype(float); W.paste(big(tint(np.nan_to_num(x), 1 if k == "P" else max(.6, np.nanpercentile(x, 98)), UN), 228, 228), (8 + j * 236, 28)); d.text((8 + j * 236, 6), t, fill=FG, font=F)
for j, (k, t) in enumerate((("P3", "planted, one place a frame"), ("co0", "found: nothing planted"), ("co1", "1 level under black"), ("co2", "2 levels"), ("co8", "8 levels"))):
    x = z[k].astype(float).reshape(150, 100); W.paste(big(tint(np.nan_to_num(x), 1 if k == "P3" else max(.3, np.nanpercentile(x, 98)), UN), 228, 342), (8 + j * 236, 294)); d.text((8 + j * 236, 270), t, fill=FG, font=F)
W.save(here + "/planted.png")
g = load(sys.argv[1], find("RAPID"))["ground"]; h = load(sys.argv[2], find("RAPID")); ims = []
for q in (g, h["ground"] if h is not None else g * 0 + 16):
    y = q[:250000, 1].reshape(500, 500); ims += [np.maximum(tint(np.maximum(16 - y, 0), .3, UN), tint(np.maximum(y - 235, 0), .6, OV))]
y = g[:250000, 1].reshape(500, 500); v = np.repeat(np.clip((y - 16) * 255 / 219, 0, 255)[..., None], 3, 2).astype(np.uint8); W = Image.new("RGB", (3 * 510 - 10, 528), BG); d = ImageDraw.Draw(W)
for j, (a, t) in enumerate(((v, "RAPID as players show it"), (ims[0], "the part under black (blue-green) and over white (orange)"), (ims[1], "the same in our own encoding of the visible picture"))): W.paste(Image.fromarray(a), (j * 510, 28)); d.text((j * 510 + 4, 6), t, fill=FG, font=F)
W.save(here + "/rapid.png")
