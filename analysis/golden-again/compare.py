"""compare.py OLD OUT : measures (a) to (g) of step 1 for the old values (OLD/src_, f_), the new ones (OUT/new_) and the wrong rates (OUT/w*_). Scores only, no text."""
import sys, os, glob; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+"/../golden-source"); sys.dont_write_bytecode = True
import numpy as np; from records import heads
OLD, OUT = sys.argv[1:3]; SIX = ["00828", "00552", "05980", "05736", "07272", "03862"]; ELF = np.frombuffer(b"ElfChnk\0", "u1").astype("f8"); BX = np.array([15, 1, 1, 0, 12, 1.])
def load(tag, g):
    if tag == "old": q = np.load(OLD+"/f_%s.npz" % g); return q["v"], q["m"], np.load(OLD+"/src_%s.npz" % g)["e"]
    q = np.load(OUT+"/%s_%s.npz" % (tag, g)); return q["v"], q["m"], q["e"]
def measure(v, m, e, keep=None):
    n = len(v); w = np.nan_to_num(v, nan=300.); h = [k for k, _ in heads(w, 4.5) if k+30 < n]; o = {"a50": np.percentile(e, 50), "a90": np.percentile(e, 90), "b": np.nanmedian(m), "heads": len(h), "n": np.isfinite(v).sum()}; c = []; d = []; s = []; b = []; rd = 0; use = h if keep is None else [k for k in h if min([abs(k-q) for q in keep]+[99]) <= 3]
    for k in use: c.append(((w[[k, k+1]]-42)**2).sum()+(w[[k+2, k+3, k+6, k+7, k+11, k+12, k+13, k+14]]**2).sum()); b.append(((w[k+24:k+30]-BX)**2).mean())
    o["loose"] = sum(x-k for k, x in zip(h, h[1:]) if x-k <= 4000 and (x-k) % 8 == 0 and abs(w[x+8]-w[k+8]-1) < 2.5)
    for k, x in zip(h, h[1:]):
        L = x-k
        if L > 4000 or L % 8: continue
        A = np.array([L % 256, L//256]); r = np.r_[w[k+4:k+6]-A, w[x-4:x-2]-A]; q = w[x+8]-w[k+8]-1
        if keep is None or k in use: d.append((np.minimum(np.abs(r), 40)**2).mean()); s.append(min(q*q, 1600))
        if abs(r[0]+256*np.round(r[1])) <= 3 and abs(r[2]+256*np.round(r[3])) <= 3 and abs(q) < 2.5: rd += L
    W = np.lib.stride_tricks.sliding_window_view(w, 8); o["g"] = np.sqrt(((W-ELF)**2).mean(1)).min(); o["read"] = rd; R = lambda z: np.sqrt(np.mean(z)) if len(z) else np.nan
    o.update(c=R(np.array(c)/10), d=R(d), e=R(s), f=R(b)); return o, h
def table(tags, runs):
    base = {g: measure(*load("old", g))[1] for g in runs}; T = {}
    for t in tags: T[t] = {g: measure(*load(t, g), keep=base[g])[0] for g in runs}
    return T
K = ["a50", "a90", "b", "c", "d", "e", "f"]
def show(T, runs):
    for t in T: r = list(T[t].values()); print("%-9s" % t, " ".join("%s %.3f" % (k, np.nanmedian([q[k] for q in r])) for k in K), "| g %.2f | heads %d | readable %.3f, without the lengths %.3f, of %d" % (min(q["g"] for q in r), sum(q["heads"] for q in r), sum(q["read"] for q in r)/sum(q["n"] for q in r), sum(q["loose"] for q in r)/sum(q["n"] for q in r), sum(q["n"] for q in r)))
if __name__ == "__main__":
    print("six runs, medians over runs (a overlaps 50, 90%; b misfit; c head; d lengths; e number; f tokens)"); w = sorted({os.path.basename(f)[:-10] for f in glob.glob(OUT+"/w*_*.npz")}, key=lambda q: abs(float(q[1:]))); show(table(["old", "new", "fit"]+w, SIX), SIX)
    R = [g for g in sorted(f[-9:-4] for f in glob.glob(OUT+"/new_*.npz")) if os.path.exists(OLD+"/f_%s.npz" % g)]; print("all %d runs" % len(R)); T = table(["old", "new", "fit"], R); show(T, R); rng = np.random.default_rng(1)
    for x in ("new", "fit"):
      for k in K: d = np.array([T[x][g][k]-T["old"][g][k] for g in R]); d = d[np.isfinite(d)]; print("   "+x+" %s: less old, mean %+.4f, spread of the mean %.4f (%d runs)" % (k, d.mean(), np.std([d[rng.integers(0, len(d), len(d))].mean() for _ in range(2000)]), len(d)))
