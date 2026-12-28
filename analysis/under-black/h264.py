"""The visible picture of an H.264 video encoded once with H.264 at its own rate and at half of it, for the videos whose H.264 copy stands out. python3 h264.py SCRATCHFOLDER VIDEO..."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from under import frames, scan
from remake import rate, visible, is_flat, coder
import measure as M
for p in sys.argv[2:]:
    Y, U, V = map(np.concatenate, zip(*frames(p))); fps, kb = rate(p); A = visible(Y, U, V, is_flat(p, Y[:512])); z0 = scan(p); n = len(Y)
    for k in (None, 1, .5):
        if k:
            o = sys.argv[1] + "/one.mp4"; pipe, end = coder(o, Y.shape[2], Y.shape[1], fps, kb * k, "h264"); pipe.write(np.concatenate([x.reshape(n, -1) for x in A], 1).tobytes()); end()
        z = scan(o) if k else z0; s = f"{os.path.basename(p)}, " + (f"remake at {kb * k:.0f} kbit/s" if k else "the video")
        for e, t in (("lo_", "under black"), ("hi_", "over white")):
            if e + "m" in z and z[e + "e"].sum() and e + "m" in z0: a, b = M.maps(z0, e), M.maps(z, e); q = b[0]; h = [np.nanmean(x) for x in (q[:16, :16], q[:, 16:], q[16:, :16])]; s += f" | {t} {100 * z[e + 'count'].mean():.2f}%, average depth in the first block {h[0]:.2f}, right of it {h[1]:.2f}, below it {h[2]:.2f}, maps alike {M.corr(a[0].ravel(), b[0].ravel()):.2f}"
        print(s, flush=True)
