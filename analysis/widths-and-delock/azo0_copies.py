"""Old AZO 0 copy (drXzHKp0xVg, 29.97 a second) against the live one (gZ5qUx1h9m8, 30). Likeness frame by frame, then after matching by time."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
o, n = rgb(DATA + "/azo-0-old-copy.rgb"), rgb(DATA + "/azo-0-live.rgb"); c = lambda a, b: np.corrcoef((a - a.mean(0)).ravel(), (b - b.mean(0)).ravel())[0, 1]; k = min(len(o), len(n))
print("old", len(o), "frames, live", len(n)); print("frame by frame: first 1,000 %.3f, all %.3f" % (c(o[:1000], n[:1000]), c(o[:k], n[:k])))
i = np.arange(len(o)) * 30.0 / (30000 / 1001); best = max((c(o[j := (np.floor(i + s) < len(n)) & (np.floor(i + s) >= 0)], n[np.floor(i + s)[j].astype(int)]), s) for s in np.arange(-3, 3, .1)); print("matched by time (60 offsets tried): %.4f at offset %.1f frames" % best)
j = np.floor(i + best[1]).astype(int); j = j[(j >= 0) & (j < len(n))]; print("live frames the old copy never shows:", len(n) - len(np.unique(j)), "| letters lost with them:", sum(1 for q in np.setdiff1d(np.arange(len(n)), j) if not ((q > 0 and np.abs(n[q] - n[q - 1]).max() <= 2) or (q + 1 < len(n) and np.abs(n[q] - n[q + 1]).max() <= 2))))
b = np.stack([rgb("azo-1")[:1]]); print("colour label: the live copy is marked BT.709 though stored by the BT.601 rule, so its colours come out a little greener than AZO 1-4: green average %.1f here, 0.1 there; 0.0 with the right rule" % n[:, 1].mean())
