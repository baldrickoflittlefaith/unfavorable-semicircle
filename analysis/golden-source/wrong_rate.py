"""wrong_rate.py DIR : the same reading at wrong rates: are there record heads? Six runs."""
import sys, numpy as np, final as f; from records import heads
D = sys.argv[1]
for q in (1, .99, .995, 1.005, 1.01, 1.02):
    f.R = 171.485*q; n = 0; m = 0; d = []; e = []
    for g in ("00828", "00552", "05980", "05736", "07272", "03862"):
        y = np.load(D+"/src_%s.npz" % g)["y"].astype("f8"); p, _ = f.start(y); v, a, b = f.read(y, p); h = heads(v, 4.5); n += len(h); d += list(np.diff([k for k, _ in h])); e.append(np.nanmedian(a))
    d = np.array(d); print("rate %.3f: misfit %.2f, heads %d, distances that divide by 8: %d of %d" % (f.R, np.median(e), n, (d % 8 == 0).sum(), len(d)), flush=True)
