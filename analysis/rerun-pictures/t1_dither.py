"""Test 1: the 20 dithering methods on the separated pictures.   nice PY -B analysis/rerun-pictures/t1_dither.py closed|gaps real|made|shuffled   (project folder)
closed: the part closed up, old functions of analysis/dithering/methods.py unchanged. gaps: the part in its own places; places of the other picture count for nothing."""
import sys; sys.path[:0] = ["analysis/dithering", "analysis/rerun-pictures"]
MODE, WHAT = sys.argv[1:3]; sys.argv = sys.argv[:1]
from methods import *
import woven_parts as parts
L = parts.lattice(); T = {}
for k, (a, w) in L.items():
    if MODE == "gaps": T[k] = (a, w.astype(np.float32))
    elif "first" not in k: T[k] = (np.ascontiguousarray(parts.close(a, w)[0]), None)
if MODE == "closed": T["GOLDEN TL even rows"] = (np.ascontiguousarray(P["GOLDEN TL"][::2]), None)
def msmooth(x, w, s): return np.dstack([gaussian_filter(x[..., k].astype(np.float32) * w, s, mode="constant") for k in range(x.shape[2])]) / np.maximum(gaussian_filter(w, s, mode="constant"), 1e-6)[..., None]
def measure(a, w, q):
    m = dots(a) * w[..., None]; s = msmooth(m, w, 4.) * w[..., None]; return pairs(m, s, q), pairs(m, s, ~q)
def grun(a, w, few=False):
    "run() of methods.py with the hidden places left out"
    q = squares(*w.shape); F, H = measure(a, w, q); seen = a[w > 0].reshape(-1, 1, 3)
    pals = {"8 pure": PAL["8 pure"]} if few else {"8 pure": PAL["8 pure"], "16 VGA": PAL["16 VGA"], "27": PAL["27"], "own 16": own(seen)}
    m = dots(a); est = {s: (msmooth(m[..., :3], w, s) * 255, msmooth(a, w, s)) for s in (2.5, 4.)}; best = {}
    for n, f, t, o in cands(est, pals):
        g, h = measure(o, w, q); ok = np.isfinite(g) & np.isfinite(F)
        if ok.sum() < .6 * np.isfinite(F).sum(): continue
        v = gap(g, F)
        if n not in best or v < best[n][0]: best[n] = (v, gap(h, H), f, t)
    return gap(F, H), sorted((b[1], n, b[2], b[3], b[0]) for n, b in best.items())
go = lambda a, w, few=False: run(a, few) if w is None else grun(a, w, few)
if WHAT == "real":
    for k, (a, w) in T.items(): report(f"{k} [{MODE}]", *go(a, w))
elif WHAT == "shuffled":
    r = np.random.default_rng(5)
    for k, (a, w) in T.items():
        b = a.copy(); u = np.ones(a.shape[:2], bool) if w is None else w > 0
        for y in range(0, a.shape[0], 8):
            for x in range(0, a.shape[1], 8):
                c = u[y:y + 8, x:x + 8]; v = b[y:y + 8, x:x + 8][c]; b[y:y + 8, x:x + 8][c] = r.permutation(v)
        report(f"shuffled in 8 x 8: {k} [{MODE}]", *go(b, w, True))
else:
    KEEP = ["random, colours apart", "random, together", "Bayer 4", "halftone 6", "blue-noise mask", "Floyd-Steinberg", "Jarvis-Judice-Ninke", "Atkinson", "one-way", "Floyd-Steinberg zigzag", "sharpening"]
    for k, (a, w) in T.items():
        one = np.ones(a.shape[:2], np.float32) if w is None else w
        # dithered on the whole lattice of the part, then hidden or closed up like the part
        full, fw = L[k] if (w is None and k in L) else (a, one); fw = fw.astype(np.float32); e = {3.: (msmooth(dots(full)[..., :3], fw, 3.) * 255,) * 2}; hit = n = clear = wrong = 0; seen = set()
        for name, f, t, o in cands(e, {"8 pure": PAL["8 pure"]}, seed=77):
            if name not in KEEP or name in seen or (name == "sharpening" and "4 rounds" not in t): continue
            seen.add(name); o = np.ascontiguousarray(parts.close(o, fw > 0)[0]) if (w is None and k in L) else o
            s, R = go(o, w, True)
            if not R or not np.isfinite(R[0][0]): print("made", k, name, "cannot be measured"); n += 1; continue
            fam = {}
            for g, _, fm, *_r in R: fam.setdefault(fm, g)
            top = min(fam, key=fam.get); other = min(v for q, v in fam.items() if q != top); ok = fam[top] <= other / 2 and fam[top] <= 2 * s; n += 1; hit += top == f; clear += ok and top == f; wrong += ok and top != f
            print(f"made {k} [{MODE}] with {name}: nearest family {top} {fam[top]:.3f}, next {other:.3f}, own halves {s:.3f}{', both marks' if ok else ''}", flush=True)
        print(f"== {k} [{MODE}]: right family {hit} of {n}; right and both marks {clear}; wrong with both marks {wrong}", flush=True)
