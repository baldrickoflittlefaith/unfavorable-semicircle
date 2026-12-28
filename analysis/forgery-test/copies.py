"""3. Could the posted LOCK come from a public copy?  Each public LOCK or RELOCK picture against our frames, frame by frame."""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[2])
import sys, glob, numpy as np
from PIL import Image
R = PROJECT + "/"; S = sys.argv[1]; V = np.fromfile(R + "viewer/composites/one-offs/lock.rgb", np.uint8).reshape(-1, 3).astype(float); RL = np.fromfile(R + "viewer/composites/one-offs/relock.rgb", np.uint8).reshape(-1, 3).astype(float); n = len(V)
P = np.asarray(Image.open(R + "sources/community-wiki/docs/june_22_LOCK_version.png").convert("RGB")).reshape(-1, 3).astype(float); un = np.setdiff1d(np.arange(62500), np.floor(np.arange(n) * 19 / 15 + .35).astype(int))
c = lambda a, b: np.corrcoef(a.ravel(), b.ravel())[0, 1]
for f in ["sources/community-wiki/docs/LOCK_composite.full.png", "sources/community-wiki/docs/LOCK_composite197.png", "sources/community-wiki/docs/RELOCK_composite.png", "sources/web-finds/tomasf.se/20170917222758_LOCK_composite.png", "sources/web-finds/tomasf.se/20180317195452_RELOCK_composite.png", "sources/web-finds/tomasf.se/20170917222805_LOCK_composite_huge.png"]:
    im = Image.open(R + f).convert("RGBA")
    if im.width > 5000: im = im.resize((im.width // 50, im.height // 50), 0)
    a = np.asarray(im); x = a[..., :3].reshape(-1, 3).astype(float); o = a[..., 3].reshape(-1) > 0; last = np.flatnonzero(o & (x.max(1) > 0)).max()
    best = max((c(x[max(0, k): min(len(x), n + k)], V[max(0, -k): max(0, -k) + min(len(x), n + k) - max(0, k)]), k) for k in range(-3, 4))
    if best[0] < .9:   # rows of unequal length: follow it row by row
        rows = []; 
        for y in range(a.shape[0]): t0 = int(round(y * n / (a.shape[0] - .4))); s = [(c(a[y, 1:190, :3].astype(float), V[t:t + 189]) if a[y, 1:190, :3].std() > 3 and V[t:t + 189].std() > 0 else 0, t) for t in range(max(0, t0 - 230), min(n - 190, t0 + 230))]; rows.append(max(s)) if s else None
        r = np.array([q[0] for q in rows if q[0] > 0]); print(f, im.size, " best straight fit %.3f" % best[0], " row by row: middle %.4f, rows over 0.98: %d of %d" % (np.median(r), (r > .98).sum(), len(r))); continue
    print(f, im.size, "last coloured pixel", last, " fit with our frames in order %.4f at shift %d" % best)
print("RELOCK against LOCK frame by frame %.4f; same length %s" % (c(RL, V), len(RL) == n))
