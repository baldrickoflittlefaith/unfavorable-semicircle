"""hue2.py OUTDIR: test 3 with the later mark (a stretch with 30 or more pairs and A of 0.2 or more). 20 places for each size of a layer laid on by us."""
import sys; sys.path.insert(0, "analysis/mnat-round9"); from hue import *
rng = np.random.default_rng(10)
for n, p in L:
    c = np.load(O/(n+".npy")).astype(np.int16); c = c[-51000:] if "HARVEST" in n else c; a, m, b = shares(c); ok = m >= 30; hot = np.flatnonzero(ok & (a >= .2)); out = []
    print("%-21s stretches judged %2d of 64; highest A in them %.3f; marked: %s" % (n, ok.sum(), a[ok].max() if ok.any() else 0, (hot+1).tolist()), end="", flush=True)
    if n != "BREADTH 0" and ok.any():
        for sh in (.01, .02, .05):
            k = int(len(c)*sh); got = 0
            for _ in range(20):
                s = int(rng.integers(len(c)-k)); d = c[max(0, s-len(c)//32):s+k+len(c)//32].copy(); s0 = s-max(0, s-len(c)//32); x = d[s0:s0+k].astype(float); z = hue(c)[rng.integers(0, len(c), k)]; mx, mn = x.max(1), x.min(1); f = lambda t: mn+(mx-mn)*np.clip(2-np.abs((z/60-t+3) % 6-3), 0, 1); d[s0:s0+k] = np.stack([f(0), f(2), f(4)], 1).round()
                aa, mm, _ = shares(d, max(1, round(64*len(d)/len(c)))); got += bool(((aa >= .2) & (mm >= 30)).any())
            out.append("%d %%: %d/20" % (100*sh, got))
    print("; laid on by us, seen:", ", ".join(out) if out else "-", flush=True)
