"""figure.py R20.npz belt-20-table.tsv CLASSES.pkl OUT.png : left the table, one byte a square; right the sizes of rows 1 to 104 against genuine call boxes of two versions."""
import sys, pickle, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
F = lambda s: ImageFont.truetype(subprocess.run(["fc-match", "-f", "%{file}", "sans"], capture_output=True, text=True).stdout, s); INK, DIM, HUE, ORA, BG = (235, 235, 235), (170, 170, 170), (70, 150, 240), (235, 150, 60), (12, 12, 12)
D = np.load(sys.argv[1])["D"]; S = np.array([int(l.split("\t")[1]) for l in open(sys.argv[2]).readlines()[1:-1]]); C = pickle.load(open(sys.argv[3], "rb")); R = np.roll(D, -23, 1)
im = Image.new("RGB", (1400, 1000), BG); d = ImageDraw.Draw(im); X, Y, W, H = 24, 150, 816, 760
g = np.clip(abs(R)/110, 0, 1)[..., None]; c = np.where(R[..., None] > 0, np.array(ORA), np.array(HUE)); im.paste(Image.fromarray((np.array(BG)*(1-g)+c*g).astype("u1")).resize((W, H), Image.NEAREST), (X, Y)); u = W/68
d.text((24, 14), "BELT 20 at 4:34: 141 rows of 68 bytes", fill=INK, font=F(32)); d.text((24, 58), "orange: above zero, blue: below zero", fill=DIM, font=F(24))
for a, b, t, k in ((0, 4, "kind", 0), (8, 12, "owner", 0), (12, 16, "name", 1), (16, 20, "no.", 0), (24, 28, "size", 0), (28, 32, "position", 1), (32, 68, "always zero", 0)):
    d.line([(X+a*u+2, 144), (X+b*u-2, 144)], fill=INK, width=3); q = d.textlength(t, font=F(20)); d.text((max(X, X+(a+b)/2*u-q/2), 118-(24 if k else 0)), t, fill=INK, font=F(20))
x0, w = 890, 480; d.text((x0, 14), "Sizes of 104 of its entries", fill=INK, font=F(28)); d.text((x0, 52), "and of call boxes in public files", fill=INK, font=F(28)); B = np.arange(240, 441, 8)
def bars(v, y, col, t, wt=None):
    h = np.histogram(v, B, weights=wt)[0]; h = h/h.max()*190; d.text((x0, y-232), t, fill=INK, font=F(24)); d.line([(x0, y), (x0+w, y)], fill=DIM, width=2)
    for i, z in enumerate(h):
        if z >= 2: d.rectangle([x0+i*w/(len(B)-1)+1, y-z, x0+(i+1)*w/(len(B)-1)-2, y-1], fill=col)
G = lambda v: (np.concatenate([a[:, 4] for a in C[("K2Node_CallFunction", v)]]), np.concatenate([np.full(len(a), len(a)**-.5) for a in C[("K2Node_CallFunction", v)]]))
bars(S[1:105], 340, ORA, "BELT 20"); bars(*(lambda a: (a[0], 610, HUE, "Unreal 4.8", a[1]))(G(451))); bars(*(lambda a: (a[0], 880, DIM, "Unreal 4.7", a[1]))(G(434)))
for v in (250, 300, 350, 400): d.text((x0+(v-240)/200*w-20, 888), str(v), fill=DIM, font=F(22))
d.text((x0+150, 918), "size in bytes", fill=DIM, font=F(22)); d.text((24, 926), "Time runs downward, 5.26 ms a row", fill=DIM, font=F(24)); im.save(sys.argv[4])
