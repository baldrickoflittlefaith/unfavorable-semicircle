"""How many saved frames each colour lasts, for every video, and whether a "held" group is really a small closed ring.
nice PYTHON -B analysis/turned-shapes/holds.py > analysis/turned-shapes/holds.txt"""
import sys; sys.path.insert(0, "analysis/turned-shapes"); from common import *
os.makedirs(TMP + "/q", exist_ok=True); L = lambda x: float(np.linalg.norm(x, axis=1).mean())
def closing(P):
    """groups of n points, n = 3..12: how close the last is to the first at the best place, against the middle of the places at the same spacing. Below 0.7 is listed"""
    out = []
    for n in range(3, 13):
        d = np.linalg.norm(P[n - 1:] - P[:-(n - 1)], axis=1); m = len(d) // n * n
        if m < 20 * n: continue
        r = d[:m].reshape(-1, n).mean(0); out.append((round(float(r.min() / max(np.median(r), 1e-9)), 2), n, int(r.argmin())))
    return [x for x in out if x[0] < .7]
for n in names():
    if "stem-one-round" in n: continue                          # another agent's piece of STEM, not a video
    P = raw(n); Q, h, s, note = hold(P); np.save(f"{TMP}/q/{n.replace('/', '_')}.npy", Q.astype(np.float32)); x = ""
    if h == 6 and "slips 0" in note:
        d = np.abs(np.diff(P, axis=0)).max(1); k = max((np.bincount(np.flatnonzero(d > max(2, np.percentile(d, p))) % 6, minlength=6) for p in (90, 99, 99.9)), key=lambda c: c.max() / max(c.sum(), 1)).argmax() + 1
        g = P[k:k + (len(P) - k) // 6 * 6].reshape(-1, 6, 3); st = [L(g[:, i + 1] - g[:, i]) for i in range(5)]; r = int(np.argmin(st)); g = np.delete(g, r + 1, 1); x = "group of 5 after dropping the repeat: 1st-5th %.2f, 1st-3rd %.2f, 2nd-4th %.2f, 1st-2nd %.2f, 4th-5th %.2f; repeat step %.2f" % (L(g[:, 0] - g[:, 4]), L(g[:, 0] - g[:, 2]), L(g[:, 1] - g[:, 3]), L(g[:, 0] - g[:, 1]), L(g[:, 3] - g[:, 4]), st[r])
    elif h == 1 and len(Q) > 200: x = "closing groups: " + str(closing(Q)) if closing(Q) else ""
    print(f"{n:34s} frames {len(P):8d}  colours {len(Q):8d}  hold {h}  share {s:.2f}  {note}  {x}", flush=True)
