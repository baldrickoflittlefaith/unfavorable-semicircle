"""Draws which pixels of LOCK reach the video (lock-strip.png). Run from the project folder: nice python3 -B analysis/diagrams-sound/lock_strip.py
The pixels are the ones posted in June 2022, the frames are the video's. The fit is the one in analysis/june-2022/lock_missing.py: 38 pixels a second, 30 frames a second."""
import sys; sys.path.insert(0, "analysis/diagrams-sound")
from look import *; from PIL import Image
P = np.asarray(Image.open("sources/community-wiki/docs/june_22_LOCK_version.png").convert("RGB")).reshape(-1, 3).astype(int); V = np.fromfile("viewer/composites/one-offs/lock.rgb", np.uint8).reshape(-1, 3).astype(int); n = np.arange(len(V))
def fit(off): i = np.floor(n * 38 / 30 + off + 1e-9).astype(int); g = i < len(P); return np.corrcoef(P[i[g]].ravel(), V[g].ravel())[0, 1]
off = max(np.arange(-1, 2.01, .05), key=fit); i = np.floor(n * 38 / 30 + off + 1e-9).astype(int); g = i < len(P); i = i[(i >= 0) & g]; seen = np.zeros(len(P), bool); seen[i] = True
print("best offset %.2f, match %.4f; pixels in no frame %d of %d, one in %.2f" % (off, fit(off), (~seen).sum(), len(P), len(P) / (~seen).sum()))
if __name__ == "__main__":
    N = 19; lit = P.max(1) > 60; best = max((lit[a:a + N].sum() + lit[a:a + N][~seen[a:a + N]].sum() * 2 - 3 * (P[a:a + N].max(1) < 25).sum(), a) for r in range(20, 230) for a in range(r * 250, r * 250 + 230) if seen[a] and seen[a + N - 1])[1]; a = int(sys.argv[1]) if sys.argv[1:] else best
    f = np.flatnonzero((i >= a) & (i < a + N)); print("pixels", a, "to", a + N - 1, "row", a // 250 + 1, "column", a % 250 + 1, "| frames", f[0], "to", f[-1], "| dropped", (~seen[a:a + N]).sum(), "| largest difference frame to pixel", np.abs(V[f] - P[i[f]]).max())
    u = n * 38 / 30 + off; fig = plt.figure(figsize=(10, 6.6)); ax = bare(fig.add_axes([.02, .0, .96, 1])); ax.set_xlim(a - .05, a + N + .4); U = (N + .45) / 9.6; ax.set_ylim(0, 6.6 * U)   # one unit is one pixel, across and up
    top, low, y = 4.45 * U, 1.35 * U, lambda v: v * U
    for p in range(a, a + N):
        ax.add_patch(plt.Rectangle((p + .03, top), .94, y(1.0), fc=P[p] / 255, ec=DIM if seen[p] else ORANGE, lw=1 if seen[p] else 6))
    for j in f:
        ax.plot([i[j] + .5, u[j] + 19 / 30], [top, low + y(1.0)], color=INK, lw=2); ax.add_patch(plt.Rectangle((u[j], low), 38 / 30, y(1.0), fc=V[j] / 255, ec=DIM, lw=1))
    for h, t, c in ((6.2, "LOCK's picture: 19 pixels, half a second", INK), (5.78, "Orange: in no frame of the video", ORANGE), (.95, "LOCK's video: 15 frames, the same half second", INK), (.45, "A line joins each frame to the pixel it shows", DIM)): ax.text(a, y(h), t, va="center", color=c)
    fig.savefig(O + "lock-strip.png", dpi=100)
