"""Check 3: columns of a picture against columns of MOTH laid out at many widths, stretched by any amount. nice python -B analysis/cullet-moth/resized.py TARGET"""
from search import *; from PIL import Image; Image.MAX_IMAGE_PIXELS = None
tn = sys.argv[1]; U = moth_uv()[::3]; U = np.r_[U, U[:400000]]; NR = PERIOD // 3
W = [99, 297, 891, 1782, 2673, 1336.5, 445.5, 192, 160, 320, 333.33, 500, 640, 166.67]; SS = np.exp(np.arange(np.log(.125), np.log(8), .04)); H = 113
if tn == "COMPOSITE": P = np.array(Image.open(DOCS + "/MOTH_composite.full.png").convert("RGB")).astype(np.float32); W = [15969 / 6, 2673]; P = P[:, ::1]
elif tn == "THUMB": P = np.array(Image.open(DOCS + "/MOTH_composite.png").convert("RGB")).astype(np.float32); W = [15969 / 6, 2673]; H = len(P); SS = np.r_[SS, 2744 / len(P)]
else: X = steps(tn)[:86880]; P = X[: len(X) // 192 * 192].reshape(-1, 192, 3)
if tn != "THUMB": SS = np.r_[SS, 1.]
r0 = np.linspace(0, len(P) - H, 4).astype(int) if len(P) > H else [0]; cx = ((np.arange(8) + .5) / 8 * P.shape[1]).astype(int); Y = np.stack([P[r:r + H, c] for r in r0 for c in cx]); Y = Y - Y.mean(1, keepdims=True); v = (Y ** 2).mean(1).sum(1); best = np.zeros((len(Y), 5))
for w in W:
    ph = (np.arange(8 if w < 300 else 32) + .5) / (8 if w < 300 else 32) * w; R = int(NR / w); lim = len(U) - 1
    for s in SS:
        off = np.floor(s * np.arange(H) + 1e-9); base = (np.arange(R)[:, None] * w + ph).ravel()
        if tn != "THUMB" and off[-1] * w > 1.9 * NR: continue      # over one whole round (this wrongly left out the thumbnail at first)
        I = (base[:, None] + off * w).astype(np.int64) % NR; M = U[I]; M = M - M.mean(1, keepdims=True); a, b, c = (M[..., 0] ** 2).mean(1) + 1e-3, (M[..., 1] ** 2).mean(1) + 1e-3, (M[..., 0] * M[..., 1]).mean(1); det = a * b - c * c
        for d in (1, -1):
            T = Y[:, ::d].transpose(1, 0, 2).reshape(H, -1).astype(np.float32) / H; p = (M[..., 0] @ T).reshape(len(M), -1, 3); q = (M[..., 1] @ T).reshape(len(M), -1, 3)
            r = ((p * p).sum(2) * b[:, None] + (q * q).sum(2) * a[:, None] - 2 * (p * q).sum(2) * c[:, None]) / det[:, None] / v; j = r.argmax(0); z = r[j, np.arange(len(Y))]
            for g in np.flatnonzero(z > best[:, 0]): best[g] = z[g], w, s * d, base[j[g]], g
print("%s: rows used %d of %d, %d column windows | best R2 %.3f, median %.3f" % (tn, H, len(P), len(Y), best[:, 0].max(), np.median(best[:, 0])))
print("   best five (R2, W, stretch, start):", [tuple(np.round(b[:4], 3).tolist()) for b in best[best[:, 0].argsort()[::-1][:5]]], flush=True)
