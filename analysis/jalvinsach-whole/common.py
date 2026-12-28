"Shared: JALVINSACH as 250 x 1,000 x 3, HARVEST without its repeated frames, the 700 marks."
import numpy as np
O = "viewer/composites/one-offs/"
J = np.fromfile(O + "jalvinsach.rgb", np.uint8).reshape(250, 1000, 3).astype(int)
HV = np.fromfile(O + "harvest.rgb", np.uint8).reshape(700, 750, 3).astype(int)[:, np.arange(750) % 15 != 8]
H = (HV[0].min(1) > 128).astype(int)                      # 1 = white, 370 of 700
MID, HIGH = (J >= 50) & (J <= 177), J > 177; LIT = J >= 50; lit = LIT.any(2)
GRID = np.arange(1000) % 12 == 6                          # columns 7, 19, 31 ... counted from 1
LINES = [i - 1 for i in (172, 298, 356, 601, 671, 941)]   # other upright lines (stripes.txt)
def runs_shuffled(h, g):
    "run lengths in random order, white among white, black among black"
    e = np.flatnonzero(np.diff(h)) + 1; b = np.r_[0, e, len(h)]; L = np.diff(b); c = h[b[:-1]]; o = L.copy()
    for v in (0, 1): k = np.flatnonzero(c == v); o[k] = L[g.permutation(k)]
    return np.repeat(c, o)
def shifts(L=lit, h=H, lo=-40, hi=40, rows=range(1, 250), skip=None):
    "for each row the shift with fewest lit pixels on white marks (H laid again and again), in standard units; and all scores"
    S = np.arange(lo, hi + 1); T = np.stack([np.roll(np.tile(h, 4), s)[700:1700] for s in S]).astype(float); u = np.ones(1000, bool)
    if skip is not None: u[skip] = False
    X = L[list(rows)][:, u].astype(float); T = T[:, u]; n = X.sum(1, keepdims=True); p = T.mean(1)[None]; z = (X @ T.T - n * p) / np.sqrt(np.maximum(n, 1) * p * (1 - p)); return S[z.argmin(1)], z
