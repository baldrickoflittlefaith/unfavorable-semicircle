"""Part 2: CLEAN, a video nobody has posted a full version of.  python3 -I clean.py YUVDIR"""
import sys, os, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fill import *; from checks import *; from lock2 import k2
S = sys.argv[1]; Y = np.load(S + "/clean.npy").astype(float); Y = Y.reshape(8, 31714, 3)
def rgb(q): y = (q[..., 0] - 16) * 255 / 219; u = (q[..., 1] - 128) * 255 / 224; v = (q[..., 2] - 128) * 255 / 224; r = y + 1.402 * v; b = y + 1.772 * u; return np.clip(np.rint(np.stack([r, (y - .299 * r - .114 * b) / .587, b], -1)), 0, 255)
V = rgb(Y); print("frames per video 31714 x 31/30 =", round(31714 * 31 / 30, 1), "; 512 x 512 / 8 = 32768"); print("last frames of each video all alike:", [int((np.abs(np.diff(V[v][::-1][:50], axis=0)).max(1) > 3).argmax()) for v in range(8)])
def place(k): j = np.floor((np.arange(31714) * 31 + k) / 30).astype(int); X = np.zeros((262144, 3)); K = np.zeros(262144, bool); m = j < 32768; [(X.__setitem__(v * 32768 + j[m], V[v][m]), K.__setitem__(v * 32768 + j[m], True)) for v in range(8)]; return X.reshape(512, 512, 3), K.reshape(512, 512)
out = []
for k in range(30):
    X, K = place(k); g = X.mean(2); m = K[1:] & K[:-1]; out.append((round(float(np.abs(np.diff(g, axis=0))[m].mean()), 4), k))
out.sort(); print("offset k/30 found by how well rows agree (lower is better):", out[:5], " worst", out[-1], " (10/30 is what LOCK and BRILL 49999 use)"); K0 = out[0][1]
for k in (K0,) if len(sys.argv) < 3 else (int(sys.argv[2]),):
    X, known = place(k); phase = ((np.arange(262144) % 32768) % 31).reshape(512, 512); U = [p for p in range(31) if known[phase == p].mean() < .01]; print("offset used", k, " phases missing", U, " pixels missing", (~known).sum())
    X[~known] = 0; hid = (phase == (U[0] + 1) % 31) & known; W = fills(X, known & ~hid, (1,)); print("FAIR SCORE on", hid.sum(), "hidden pixels; lit share", (X[hid].mean(1) > 40).mean().round(3), "; overall spread", X[known].mean(1).std().round(1))
    for n, x in W.items(): d = score(x, X, hid); w = np.abs(x[hid] - X[hid]).max(1); print(f"  {n:16s} fit {d['fit']:.3f}  mean error {d['error']:.1f}  lit or dark right {d['litdark']:.3f}  colour right within 8: {(w <= 8).mean():.3f}")
    Z = fills(X, known, (1, 2, 3)); np.save(S + "/cleanfill.npy", np.stack([Z["D model draw 1"], Z["N nearest"], Z["M model mean"]]).astype(np.uint8)); np.save(S + "/cleanknown.npy", known)
    print("CHECKS: shown / unseen / chance"); rows = {n: table(x, phase, U)[0] for n, x in Z.items()}
    for c in rows["N nearest"]:
        if c[0] != "k": print("  " + c); [print(f"      {n:16s} {r[c][0]:8.3f} {r[c][1]:8.3f}  {r[c][2]:.2g}{'  F' if not r[c][2] >= .001 else ''}") for n, r in rows.items()]
    print("  l learned test (first 6 controls)", flush=True)
    for n, x in Z.items():
        if n[-1] in "23": continue
        a, c = learned(x, phase, U, most=6); print(f"      {n:16s} {a:.4f}  controls {min(c):.4f} to {max(c):.4f}{'  F' if a > max(c) and a > .52 else ''}", flush=True)
