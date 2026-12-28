"""The best fits lined up: target (left), model as fitted (right), two sides. usage: overlay.py WORK all.pkl OUT.png"""
import sys, os, pickle, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shape import even, norm
from PIL import Image
W = sys.argv[1]; M = dict(pickle.load(open(sys.argv[2], "rb"))); B = pickle.load(open(W + "/best.pkl", "rb")); rows = []
def im(P, a, b, d):
    I = np.zeros((260, 260)); o = np.argsort(P[:, d]); x = ((P[o][:, [a, b]] + 2.2) / 4.4 * 260).astype(int).clip(0, 259); z = P[o, d]; I[x[:, 1], x[:, 0]] = 70 + 185 * (z - z.min()) / np.ptp(z); return I
for n in ("dual", "locus1", "locus"):
    for t in ("plain", "stretch"):
        x = [b for b in B if b[0] == n and b[1] == t][0]; st = t == "stretch"; Q = norm(even(np.load(f"{W}/{n}.npy")), st); P = norm(M[x[4]], st) @ x[5][:3, :3].T + x[5][:3, 3]; print(n, t, round(x[2], 3), x[4])
        rows.append(np.hstack([im(Q, 0, 1, 2), im(P, 0, 1, 2), im(Q, 0, 2, 1), im(P, 0, 2, 1)]))
Image.fromarray(np.vstack(rows).astype("u1")).save(sys.argv[3])
