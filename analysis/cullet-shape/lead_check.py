"""Second check that CULLET is a surface of four-cornered faces, from the video's own frames only.   nice python -B lead_check.py OUT.png"""
import sys, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
x = np.fromfile("viewer/composites/one-offs/cullet.rgb", "u1").reshape(-1, 3).astype(float); n = len(x) // 6
g = x[:n * 6].reshape(n, 6, 3); p = g[:, [0, 1, 2, 4, 5]]          # place 3 repeats place 2
size = np.linalg.norm(p - p.mean(1, keepdims=True), axis=2).mean(1); d = lambda a, b: np.linalg.norm(p[:, a] - p[:, b], axis=1)
for lo, hi in ((1.5, 3), (3, 6), (6, 999)):
    s = (size >= lo) & (size < hi); print("faces of size %g to %g: %6d | 5th within 1.8 of the 1st: %.3f | 4th: %.3f | 3rd: %.3f | 2nd: %.3f" % (lo, hi, s.sum(), *[(d(0, k)[s] < 1.8).mean() for k in (4, 3, 2, 1)]))
q = p[:, :4]; s = size > 3; v = q[s] - q[s].mean(1, keepdims=True); sv = np.linalg.svd(v, compute_uv=False); print("larger faces: thickness against middle width, median %.3f (0 is a flat face)" % np.median(sv[:, 2] / sv[:, 1]))
turn = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 1]); t2 = np.cross(q[:, 3] - q[:, 2], q[:, 0] - q[:, 3]); print("larger faces: both halves turn the same way %.3f" % ((turn * t2).sum(1)[s] > 0).mean())
c = q.mean(1); step = np.linalg.norm(np.diff(c, axis=0), axis=1); print("from one face's middle to the next: median %.2f, over 15 levels at %d places" % (np.median(step), (step > 15).sum()))
nrm = turn + t2; nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-9
m = c.mean(0); u, _, w = np.linalg.svd(c[::7] - m, full_matrices=False)
fig, ax = plt.subplots(1, 3, figsize=(24, 9), facecolor="#0b0b0c")
for a, (yaw, pitch) in zip(ax, ((0, 0), (.7, .35), (np.pi - .7, .35))):
    R = np.array([[np.cos(yaw), 0, np.sin(yaw)], [0, 1, 0], [-np.sin(yaw), 0, np.cos(yaw)]]); T = np.array([[1, 0, 0], [0, np.cos(pitch), -np.sin(pitch)], [0, np.sin(pitch), np.cos(pitch)]])
    M = T @ R @ w; Q = (q - m) @ M.T; o = np.argsort(Q[:, :, 2].mean(1)); sh = np.abs((nrm @ M.T)[:, 2])
    a.add_collection(PolyCollection(Q[o][:, :, :2], facecolors=plt.cm.gray(.15 + .8 * sh[o]), edgecolors="none")); a.set_xlim(-130, 130); a.set_ylim(-100, 100); a.set_aspect("equal"); a.axis("off")
plt.tight_layout(); plt.savefig(sys.argv[1], facecolor=fig.get_facecolor())
