"""BROTHER: does the middle square carry the 8 x 8 grid of JPEG? python -B jpeg.py WORK ; after levels.py. marks: CHECKS.txt, test 3c."""
from brother import *
L = np.load(W + "/levels.npy"); S = sorted({int(i) + k for i in L for k in (-2, -1, 0, 1, 2)})
def look(I, nm):
    v = np.round(I).astype(int); li = ((v > 20).sum(2) * IN).astype(float); off = (((v > 20) & ~np.isin(v, S)).sum(2) * IN).astype(float); dev = off - li * off.sum() / li.sum(); out = {}
    for n, k, f0 in (("columns", X, .125), ("rows", Y, .125), ("slant down", X - Y + 511, .0884), ("slant up", X + Y, .0884)):
        a = np.bincount(k.ravel(), dev.ravel()); b = np.bincount(k.ravel(), li.ravel()); p = np.where(b > 20, a / np.sqrt(np.maximum(b, 1)), 0); p = p - gaussian_filter(p, 6); fr = np.arange(.05, .5, .0005); s = abs(np.exp(-2j * np.pi * fr[:, None] * np.arange(len(p))) @ p); q = s[abs(fr - f0) <= .002].max(); out[n] = (round(float(fr[s.argmax()]), 4), round(float(np.mean(s > q)), 3))
    print(f"{nm}: strongest rhythm, share of rhythms stronger than JPEG's:", out)
for k in Q: look(Q[k]["middle"], k + " middle"); look(Q[k]["corner"], k + " corner")
for q in (50, 75, 90): b = io.BytesIO(); Image.fromarray(np.clip(Q["WebM"]["corner"], 0, 255).astype(np.uint8)).save(b, "JPEG", quality=q); look(np.asarray(Image.open(b), float), f"control, corner as JPEG {q}")
