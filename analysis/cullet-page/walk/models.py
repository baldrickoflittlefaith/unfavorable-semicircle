"""Two views of CULLET for the 3D viewer, from the smoothed parts of analysis/shape-tools/cullet-surface-smooth.model.json.   nice python3 -B analysis/cullet-page/walk/models.py     then viewer/clouds.py and wiki/build.py
cullet-object: the whole, moved to the middle and enlarged to fill the view. cullet-kinds: one part of each kind, side by side, all at one scale. Only places are moved; no part is turned or stretched."""
import base64, json, sys; sys.path[:0] = ["tools"]
import numpy as np
from model import save, faces
O = "analysis/cullet-page/walk/"; M = json.load(open("analysis/shape-tools/cullet-surface-smooth.model.json"))["parts"]
name = {"Open sleeve": "Sleeve", "Closed body": "Hollow body, scraps", "20 rounded blocks": "20 blocks", "Large drum of 32 sides": "Large drum", "Two small drums of 32 sides": "Two small drums", "Small six-faced block": "Cube", "Three long rods": "Three rods", "Two open boxes": "Two open boxes", "Plate with openings": "Plate", "Two loose faces": "Loose faces"}
read = lambda k, t, w: np.frombuffer(base64.b64decode(k), t).reshape(-1, w)
P = {p["name"]: (read(p["points"], "<u2", 3) / 257, read(p["faces"], "<u2", 4).astype(int), read(p["number"], "<u4", 1).ravel(), p["colour"]) for p in M}
A = np.concatenate([p[0] for p in P.values()]); mid = (A.min(0) + A.max(0)) / 2; span = np.ptp(A, 0).max() * 1.04; print("box of the smoothed object", A.min(0).round(1), A.max(0).round(1))
save(O + "cullet-object.model.json", "CULLET, smoothed by this project", [faces(name[k], V - mid + span / 2, F, c, number=n) for k, (V, F, n, c) in P.items()], box=False, span=span, sent=dict(key="one-offs/cullet", frames=6))
def pieces(F, n):                      # the parts of one kind, by joined corners, the largest first
    p = np.arange(n)
    while True:
        q = p.copy(); np.minimum.at(q, F.ravel(), np.repeat(p[F].min(1), 4)); q = q[q]
        if (q == p).all(): break
        p = q
    g = p[F[:, 0]]; return sorted((np.flatnonzero(g == v) for v in set(g)), key=len, reverse=True)
rows = [["20 rounded blocks", "Small six-faced block", "Large drum of 32 sides"], ["Three long rods", "Two open boxes", "Closed body"], ["Open sleeve", "Plate with openings"]]
label = {"20 rounded blocks": "Block (20)", "Small six-faced block": "Cube", "Large drum of 32 sides": "Drum (3)", "Three long rods": "Rod (3)", "Two open boxes": "Open box (2)", "Closed body": "Hollow body", "Open sleeve": "Sleeve", "Plate with openings": "Plate"}
S = 340; cx, cy = ((60, 170, 280), (55, 160, 262), (95, 245)), (280, 180, 70); out, lab = [], []
for r, row in enumerate(rows):
    for c, k in enumerate(row):
        V, F, n, colour = P[k]; g = pieces(F, len(V)); print(k, [len(x) for x in g][:4]); f = F[g[0]]; o, i = np.unique(f, return_inverse=True); W = V[o]; W = W[:, [2, 1, 0]] * (-1, 1, 1) if np.ptp(W[:, 2]) > np.ptp(W[:, 0]) else W   # a quarter turn, so that the long side lies across
        W = W - (W.min(0) + W.max(0)) / 2; W = W + (cx[r][c], cy[r], S / 2); out.append(faces(label[k].split(" (")[0], W, i.reshape(-1, 4), colour)); lab.append(((cx[r][c] - 28, cy[r] - np.ptp(W[:, 1]) / 2 - 12, S / 2), label[k], c + 3 * r))
save(O + "cullet-kinds.model.json", "One part of each kind in CULLET, smoothed", out, labels=lab, box=False, span=S)
