"""The picture heads of LOCUS 6 with a width and height that a picture can have, and the drawings.  nice PY -B analysis/mnat-round11/locus6.py WORKFOLDER OUTFOLDER"""
import sys, os; W = sys.argv[1]; O2 = sys.argv[2]; OUT = O2; sys.argv = ["x", W + "/x6", OUT]; from games import *; from take import picture, joint; from PIL import Image
SIZES = [(w, h) for w in (16, 24, 32, 48, 64, 128, 256) for h in (w, 2 * w)]
def heads(h, g):
    out = []
    for b in (1, 4, 8, 24, 32):
        for p, m, w in lay(h, g, head(b)):
            if w <= 3:
                d, s = min((far(h, g, p + 4, struct.pack("<ii", *s))[1], s) for s in SIZES)
                if d <= 3: out.append((p, b, *s, round(w, 1), round(d, 1)))
    return sorted(out)
F = heads(hi, neg); print("backwards, heads with a usual size:", heads(hi[::-1].copy(), neg[::-1].copy())); print("forwards:", len(F)); [print("  ", q) for q in F]
# the three designs in LOCUS 6 beside those of LOCUS 2
W = os.path.dirname(W); H2 = np.load(W + "/locus2.hi.npy")[21:]; G2 = (np.load(W + "/locus2.lo.npy")[21:] > 127).astype(int); A = [2643163 + 33832 * k for k in range(3)]; Z = [1932456] + [3482924 + 33832 * k for k in (1, 2)]; q = slice(24232, 33448)
v = lambda h, g, p: near(h[p + 24232:p + 33448], g[p + 24232:p + 33448]).astype("f8"); print("likeness of the 48 x 48 pictures, LOCUS 6 (rows) against LOCUS 2:", [[round(float(np.corrcoef(v(hi, neg, a), v(H2, G2, z))[0, 1]), 2) for z in Z] for a in A])
ALL = [[(H2, G2, 1932456 + 33832 * k) for k in range(16)] + [(H2, G2, 3482924), (hi, neg, A[0])], [(H2, G2, Z[1]), (hi, neg, A[1])], [(H2, G2, Z[2]), (hi, neg, A[2])]]; big = Image.new("RGB", (1240, 860), (128,) * 3)
def both(copies, off, n): h = np.concatenate([a[p + off:p + off + n] for a, _, p in copies]); g = np.concatenate([b[p + off:p + off + n] for _, b, p in copies]); return joint(h, g, [k * n for k in range(len(copies))], n)
for k, c in enumerate(ALL): a, own, oth = picture(both(c, 24192, 40 + 9216), 48, 48, 32); print("copies", len(c), "rows agree", round(own, 3), "best other width", oth[1], round(oth[0], 3)); big.paste(Image.fromarray(a).resize((384, 384), 0), (10 + 410 * k, 8))
for k, p in enumerate((3453436, 3468180)): a, _, _ = picture(joint(H2, G2, [p], 14740), 140, 35, 24); big.paste(Image.fromarray(a).resize((840, 210), 0), (200, 400 + 228 * k))
big.save(O2 + "/locus2-pictures.png")
