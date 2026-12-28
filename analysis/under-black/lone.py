"""LONE's finest key frames: visible picture, and the levels 4 to 28 stretched. python3 analysis/under-black/lone.py OUT.png [VIDEO frames...]   (default LONE)"""
import glob, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from under import frames
p = sys.argv[2] if len(sys.argv) > 2 else "one-offs/second-channel/LONE-k_HC_6gdnxk.webm"; T = [int(x) for x in sys.argv[3:]] or [0, 476, 954, 1431, 1909, 2386]
Y, U, V = map(np.concatenate, zip(*frames(p))); s = 224; F = ImageFont.load_default(size=14); W = Image.new("RGB", (len(T) * (s + 8), 2 * s + 60), (12, 12, 12)); d = ImageDraw.Draw(W); big = lambda a: Image.fromarray(a.astype(np.uint8)).resize((s, s), Image.NEAREST)
for j, t in enumerate(T):
    y = Y[t].astype(float); x = np.clip(y - 4, 0, 24); un = y < 16; c = np.zeros(y.shape + (3,)); c[~un] = np.stack([60 + (y - 16) * 8] * 3, -1).clip(0, 255)[~un]; c[un] = (np.stack([y * 0, y, y], -1) * 0 + ((16 - y) / 8).clip(0, 1)[..., None] * np.array([110, 235, 225]))[un]
    d.text((j * (s + 8) + 4, 6), f"frame {t}: as players show it", fill=(225, 225, 225), font=F); W.paste(big(np.repeat(np.clip((y - 16) * 255 / 219, 0, 255)[..., None], 3, 2)), (j * (s + 8), 26))
    d.text((j * (s + 8) + 4, s + 32), "blue-green: under black, 8 levels", fill=(225, 225, 225), font=F); W.paste(big(c), (j * (s + 8), s + 54))
W.save(sys.argv[1])
