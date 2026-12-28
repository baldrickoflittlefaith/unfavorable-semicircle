"""How near do the pixels under black lie to visibly bright ones (40 levels or more above black)? And pictures drawn from 0 to 255 instead of 16 to 235.
  python3 analysis/under-black/near.py OUT.png VIDEO:FRAME,FRAME...      from the project folder"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import distance_transform_edt as far
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from under import frames
s = 200; F = ImageFont.load_default(size=13); T = [(a.rsplit(":", 1)[0], [int(x) for x in a.rsplit(":", 1)[1].split(",")]) for a in sys.argv[2:]]; W = Image.new("RGB", (6 * (s + 6), len(T) * (2 * s + 30)), (12, 12, 12)); d = ImageDraw.Draw(W)
for i, (p, t) in enumerate(T):
    Y = np.concatenate([y for y, _, _ in frames(p)]); k = np.linspace(0, len(Y) - 1, 300).astype(int); A = []; B = []
    for y in Y[k]:
        if (y < 16).any() and (y >= 56).any(): D = far(y < 56); A.append(D[y < 16]); B.append(D[y == 16])
    A = np.concatenate(A); B = np.concatenate(B) if B else np.array([np.nan]); print(f"{os.path.basename(p)}: of the pixels under black {100 * (A <= 1.5).mean():.0f}% touch a bright pixel, {100 * (A <= 3).mean():.0f}% lie within 3 and {100 * (A <= 8).mean():.0f}% within 8 pixels of one; of those at exactly 16: {100 * (B <= 1.5).mean():.0f}, {100 * (B <= 3).mean():.0f}, {100 * (B <= 8).mean():.0f}%")
    for j, q in enumerate(t[:6]):
        for r, (lo, hi, n) in enumerate(((16, 235, "as shown"), (0, 255, "0 to 255"))): W.paste(Image.fromarray(((Y[q].astype(float) - lo) * 255 / (hi - lo)).clip(0, 255).astype(np.uint8)).resize((s, s), Image.NEAREST), (j * (s + 6), i * (2 * s + 30) + 20 + r * (s + 4)))
        d.text((j * (s + 6) + 3, i * (2 * s + 30) + 3), f"{os.path.basename(p)[:7]} {q}: shown; 0-255", fill=(225, 225, 225), font=F)
W.save(sys.argv[1])
