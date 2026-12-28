"""Do any other videos keep their colours on multiples of 16, as NEO and AZO do? Score per channel: 1 = every colour on a multiple,
0 = evenly spread. Channels hardly changing are skipped. Both the project's colours and the BT.601 correction are tried."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
import glob
def ycc(r, b): k = np.array([r, 1 - r - b, b]); return np.array([k, (np.array([0, 0, 1]) - k) / (2 - 2 * b), (np.array([1, 0, 0]) - k) / (2 - 2 * r)])
M = np.linalg.inv(ycc(.299, .114)) @ ycc(.2126, .0722); R = []
for p in sorted(glob.glob(P + "/viewer/composites/**/*.rgb", recursive=True)):
    a = np.fromfile(p, np.uint8).reshape(-1, 3).astype(np.float32); a = a[np.random.default_rng(0).integers(0, len(a), min(len(a), 60000))]; n = os.path.relpath(p, P + "/viewer/composites")
    if len(a) < 200: continue
    for t, v in (("as is", a), ("corrected", a @ M.T)):
        for c in range(3):
            u = v[:, c]; u = u[(u > 8) & (u < 247)]      # black and white would count as multiples by themselves
            if len(u) >= 100 and u.std() > 12: R.append((abs(np.exp(2j * np.pi * u / 16).mean()), n, "RGB"[c], t, len(np.unique(np.rint(u / 16)))))
R.sort(reverse=True); print(len(R), "scores from", len({r[1] for r in R}), "files. Best score of each file, 40 highest:"); seen = set()
for r in R:
    if r[1] not in seen and len(seen) < 40: seen.add(r[1]); print("%.3f %s %s %s, %d steps used" % r)
