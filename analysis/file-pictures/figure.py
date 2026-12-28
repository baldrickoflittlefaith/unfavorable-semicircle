"""figure.py WORK OUT.png : the two icons heard in BROAD, from the sound alone, beside the genuine ones. Needs icon48.npz and icon16.npz of broad_icon.py."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
W, OUT = sys.argv[1:3]; BG = (16, 16, 18); import subprocess
font = lambda s: ImageFont.truetype(subprocess.run(["fc-match", "-f", "%{file}", "sans"], capture_output=True, text=True).stdout, s)
im = Image.new("RGB", (1330, 1000), BG); d = ImageDraw.Draw(im); X = [190+i*226 for i in range(5)]
for x, t in zip(X, ("red", "green", "blue", "opacity", "in color")): d.text((x+107, 14), t, fill=(200, 200, 200), font=font(19), anchor="mt")
y = 46
for n, lab in ((48, "48 × 48"), (16, "16 × 16")):
    z = np.load(W+"/icon%d.npz" % n)
    for q, t in ((z["v"], "from BROAD's\nsound"), (z["g"], "in the genuine\nfile")):
        q = q[::-1].reshape(n, n, 4); lo, hi = np.percentile(q, (1, 99)); r = (np.clip((q-lo)/(hi-lo), 0, 1)*255).astype("u1"); d.multiline_text((14, y+80), lab+"\n"+t, fill=(225, 225, 225), font=font(19), spacing=5)
        for x, a in zip(X, [np.repeat(r[:, :, [k]], 3, 2) for k in (2, 1, 0, 3)]+[r[:, :, [2, 1, 0]]]): im.paste(Image.fromarray(a).resize((216, 216), 0), (x, y))
        y += 226
    y += 16
im.save(OUT)
