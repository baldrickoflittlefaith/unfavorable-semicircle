"""For the page SLIM, after the surface was found (24 December 2026).  nice PYTHON -B analysis/slim-page/surface_example.py   (project folder; reads the raw colours, squares.csv, corners.csv)
1. CANDIDATES for the worked example: corners whose four squares lie flat, sent three times, with their colours in rounds 1 to 6.
2. WAS THE TINT ADDED AFTER THE TURN? The tint lowers red, green or blue by about 12%, each by itself. Marks written before the run:
   (a) In round 6 the lowering must fall on the posted red, green and blue. For every corner of round 6 with an undisturbed use, a use in the tinted part of the wave gives a difference d of three numbers.
       If added after the turn, d is near 0 or near one or two of the posted axes, as in rounds 1 to 5. If turned with the points, the same holds for d turned back, and not for d as posted.
       Measure: share of differences longer than 6 levels that lie within 15 degrees of one of the six directions -R, -G, -B, -(R+G), -(G+B), -(R+B), each weighted with the undisturbed colour. AFTER if the share as posted is at least 1.5 times the share turned back, in round 6, and rounds 1 to 5 lie near the posted share.
   (b) The slow wave in brightness and the two colour differences, in the frames before and after frame 5,852 of SLIM 3. AFTER if the colour differences stay under a quarter of the brightness in both."""
import sys, collections, numpy as np
sys.path.insert(0, "analysis/slim-mesh")
from common import joined, turn
X = joined(); Q = np.loadtxt("analysis/slim-mesh/squares.csv", delimiter=",", skiprows=1, dtype=int); C = np.loadtxt("analysis/slim-mesh/corners.csv", delimiter=",", skiprows=1, dtype=int)[:, 1:]
R = 14130; sent = Q[:, [1, 2, 4]].ravel(); uses = collections.defaultdict(list)
for i, x in enumerate(sent): uses[int(x)].append(i)
inall = collections.defaultdict(list)
for s in range(len(Q)):
    for x in Q[s, 1:]: inall[int(x)].append(s)
T = 342.48; ph = (np.arange(len(X)) % T) / T * 48; clean = (ph < 18) | (ph > 47.5); tinted = (ph > 24) & (ph < 44)      # from switch.py: undisturbed from 47.3 to 19.5 of 48
if len(sys.argv) > 1:
    n = 0
    for x, u in uses.items():
        q = inall[x]
        if len(q) != 4 or len(u) != 3: continue
        c = C[Q[q, 1:]].reshape(-1, 3)
        if (c.max(0) - c.min(0) == 0).sum() != 1: continue
        fr = np.array([[2 + r * R + i for i in u] for r in (0, 1)])
        if not clean[fr].all(): continue
        n += 1
        if n <= 12: print("corner", x, "place", C[x], "squares", q, "frames, rounds 1 and 2", fr.tolist(), "colours", X[fr].astype(int).tolist())
    print("such corners with all six frames in the undisturbed part:", n); sys.exit()
def diffs(r):
    D, B = [], []
    for x, u in uses.items():
        f = np.array(u) + 2 + r * R; f = f[f < len(X)]; g = f[clean[f]]
        if len(g) == 0: continue
        b = X[g].mean(0)
        for t in f[tinted[f]]: D.append(X[t] - b); B.append(b)
    return np.array(D), np.array(B)
A6 = X[2:2 + R]; B6 = X[2 + 5 * R:2 + 6 * R]; f = turn(A6, B6); M = f(np.eye(3)) - f(np.zeros((1, 3)))       # row vectors: round 1 @ M = round 6
S = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 0], [0, 1, 1], [1, 0, 1]])
def share(D, B):
    k = np.linalg.norm(D, axis=1) > 6; D, B = D[k], B[k]; w = -S[None] * B[:, None]; c = (w * D[:, None]).sum(2) / np.linalg.norm(w, axis=2) / np.linalg.norm(D, axis=1)[:, None]; return len(D), (c.max(1) > np.cos(np.radians(15))).mean()
for r in range(6): n, s = share(*diffs(r)); print(f"2a. round {r+1}: {n} differences over 6 levels, along the posted colours {s:.3f}", end=""); D, B = diffs(r); m = B.mean(0); print("" if r < 5 else f" | turned back {share(D @ M.T, (B - B6.mean(0)) @ M.T + A6.mean(0))[1]:.3f}")
W = np.array([[.299, .587, .114], [-.169, -.331, .5], [.5, -.419, -.081]]); t = np.arange(len(X)); cut = 2 + 5 * R
for nm, a, b in (("rounds 1 to 5", 0, cut), ("after the turn", cut, len(X))):
    Z = X[a:b] @ W.T; B = np.c_[np.ones(b - a), np.cos(2 * np.pi * t[a:b] / T), np.sin(2 * np.pi * t[a:b] / T)]; c = np.linalg.lstsq(B, Z, rcond=None)[0]; e = (Z - B @ c).std(0) * np.sqrt(2 / (b - a)); print("2b.", nm, "wave in Y, U, V", np.hypot(c[1], c[2]).round(2), "error of each about", e.round(2))
c = np.linalg.lstsq(np.c_[np.ones(cut), np.cos(2 * np.pi * t[:cut] / T), np.sin(2 * np.pi * t[:cut] / T)], X[:cut], rcond=None)[0][1:] @ M @ W.T; print("    a wave of rounds 1 to 5 turned with the points would give", np.hypot(c[0], c[1]).round(2))
