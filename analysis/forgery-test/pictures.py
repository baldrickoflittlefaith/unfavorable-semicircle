"""Labelled pictures of our forgeries.  python3 -I pictures.py YUVDIR"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
S = sys.argv[1]; font = lambda n: ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans-Bold.ttf", n) if __import__("os").path.exists("/usr/share/fonts/TTF/DejaVuSans-Bold.ttf") else ImageFont.load_default(n)
def make(name, x, scale, what):
    im = Image.fromarray(x.astype(np.uint8)).convert("RGB"); im = im.resize((im.width * scale, im.height * scale), 0); o = Image.new("RGB", (im.width, im.height + 64), "white"); o.paste(im, (0, 64)); d = ImageDraw.Draw(o)
    d.text((8, 4), "OUR RECONSTRUCTION - NOT AN ORIGINAL", fill="red", font=font(22)); d.text((8, 36), what, fill="black", font=font(13))
    for y in (64 + im.height // 4, 64 + 3 * im.height // 4): d.text((im.width // 2, y), "RECONSTRUCTION, NOT AN ORIGINAL", fill="white", stroke_width=2, stroke_fill="red", font=font(26), anchor="mm")
    o.save(name); print(name, o.size)
make("OUR-RECONSTRUCTION-lock-not-original.png", np.load(S + "/lockjoint.npy")[0], 3, "LOCK 250 x 250, made from the public video. 13,158 pixels are invented.")
make("OUR-RECONSTRUCTION-golden-not-original.png", np.load(S + "/goldenfake.npy"), 1, "GOLDEN 769 x 769, from the public video. The text ink is invented.")
make("OUR-RECONSTRUCTION-brill-not-original.png", np.load(S + "/brillfake.npy"), 1, "BRILL 1000 x 1000. Everything below row 160 is invented, and 50,000 pixels above it.")
make("OUR-RECONSTRUCTION-clean-not-original.png", np.load(S + "/cleanfill.npy")[0], 2, "CLEAN 512 x 512, made from the public videos. 8,456 pixels are invented.")
