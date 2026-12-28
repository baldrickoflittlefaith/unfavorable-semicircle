"""train.py WORK PROGRAMS_LIST negative|positive|photos|fit [PHOTOGRAPHS] : the learned rule and its limits (third form in CHECKS.txt). PROGRAMS_LIST: a text file with one path of a genuine Windows program a line."""
import sys, os, io, glob, pickle, subprocess, time, numpy as np
from PIL import Image
import pictures; from pictures import plain, icons, stored; from detect import *; from losses import loss
W, L, what = sys.argv[1:4]; F = open(L).read().split(); KIND = ("file", "layer", "hiss")
if what == "negative":
    out = []; code = [plain(f) for f in F]; rng = np.random.default_rng(11)
    for i, b in enumerate(code):
        t = time.time(); other = code[(i+3) % len(code)]
        for k in range(3):
            n = min(2000000, len(b)); a = int(rng.integers(0, len(b)-n+1)); v = b[a:a+n].astype("f4"); lk = 1. if k == 0 else float(rng.uniform(.4, .97)); at, X = scan(loss(v, lk, KIND[int(rng.integers(3))], other, rng)); out.append((i, k, lk, n, at, X))
        print(os.path.basename(F[i]), "%d s" % (time.time()-t), flush=True)
    pickle.dump(out, open(W+"/negative.pkl", "wb"))
if what == "positive":
    rng = np.random.default_rng(12); code = [plain(f)[:4000000] for f in F]; pool = {}; svg = sorted(glob.glob("/usr/share/icons/Papirus/64x64/apps/*.svg")); big = icons(256, "HighContrast"); out = []; t0 = time.time()
    for s in (16, 24, 32, 48): pool[s] = icons(s, "AdwaitaLegacy")+icons(s, "HighContrast")
    for s, m in ((16, 700), (24, 600), (32, 600), (48, 500), (64, 400), (96, 200), (128, 200), (256, 70)):
        for k in range(m):
            if s in pool and rng.random() < .75: f = pool[s][int(rng.integers(len(pool[s])))]
            else: g = svg[int(rng.integers(len(svg)))]; f = io.BytesIO(subprocess.run(["rsvg-convert", "-w", str(s), "-h", str(s), g], stdin=subprocess.DEVNULL, capture_output=True).stdout)
            try: q, w = stored(f, p := int(rng.choice([4, 4, 3, 2, 1])))
            except OSError: continue
            c = code[int(rng.integers(len(code)))]; o = code[int(rng.integers(len(code)))]; a = int(rng.integers(0, len(c)-600000)); pad = 5000+len(q)//2+int(rng.integers(600)); lk = 1. if rng.random() < .3 else float(rng.uniform(.4, .99)); v = np.r_[c[a:a+pad], q, c[a+pad:a+2*pad]]
            at, X = scan(loss(v, lk, KIND[int(rng.integers(3))], o, rng)); out.append((s, p, w, lk, pad, len(q), at, X))
        print(s, "%d s" % (time.time()-t0), flush=True)
    pickle.dump(out, open(W+"/positive.pkl", "wb"))
if what == "photos":
    rng = np.random.default_rng(13); code = [plain(f)[:4000000] for f in F]; ph = [Image.open(f).convert("RGB") for f in open(sys.argv[4]).read().split("\n") if f]; ph = [i for i in ph if min(i.size) >= 256]; small = {s: icons(s, "AdwaitaLegacy") for s in (24, 32, 48)}; out = []; t0 = time.time()
    for s, m in ((24, 80), (32, 180), (48, 200), (64, 160), (96, 100), (128, 100), (200, 60), (256, 40)):
        for k in range(m):
            if s <= 48 and rng.random() < .6: f = small[s][int(rng.integers(len(small[s])))]; p = 0
            else:
                i = ph[int(rng.integers(len(ph)))]; z = float(np.exp(rng.uniform(np.log(s), np.log(min(i.size))))); a, b = (rng.random(2)*(np.array(i.size)-z)); f = i.crop((int(a), int(b), int(a+z), int(b+z))).resize((s, s)); p = int(rng.choice([4, 3, 3, 2, 1, 0]))
            q, w = stored(f, p); p = max(p, 1); c = code[int(rng.integers(len(code)))]; o = code[int(rng.integers(len(code)))]; a = int(rng.integers(0, len(c)-600000)); pad = 5000+len(q)//2+int(rng.integers(600)); lk = 1. if rng.random() < .3 else float(rng.uniform(.4, .99)); v = np.r_[c[a:a+pad], q, c[a+pad:a+2*pad]]
            at, X = scan(loss(v, lk, KIND[int(rng.integers(3))], o, rng)); out.append((s, p, w, lk, pad, len(q), at, X))
        print(s, "%d s" % (time.time()-t0), flush=True)
    pickle.dump(out, open(W+"/photos.pkl", "wb"))
if what == "fit":
    from sklearn.ensemble import HistGradientBoostingClassifier as T
    N = pickle.load(open(W+"/negative.pkl", "rb")); P0 = pickle.load(open(W+"/positive.pkl", "rb")); P = P0+pickle.load(open(W+"/photos.pkl", "rb")); xp = []; gp = []; sp = []
    for j, (s, p, w, lk, a, l, at, X) in enumerate(P):
        ok = [i for i, r in enumerate(at) if r[2] == w and r[3] == p and min(r[0]+r[1], a+l)-max(r[0], a) > .5*min(l, r[1])]; xp.append(X[ok]); gp += [j]*len(ok)
    xp = np.concatenate(xp); gp = np.array(gp); xn = np.concatenate([r[5] for r in N]); gn = np.concatenate([[r[0]]*len(r[5]) for r in N]); print("picture places", len(xp), "of", len(set(gp)), "pictures planted", len(P), "| places in code and tables", len(xn))
    make = lambda xa, xb, seed: T(max_iter=250, max_leaf_nodes=15, learning_rate=.06, l2_regularization=5., min_samples_leaf=60, random_state=seed).fit(np.r_[xa, xb][:, USE], np.r_[np.ones(len(xa)), np.zeros(len(xb))], sample_weight=np.r_[np.full(len(xa), len(xb)/len(xa)/5), np.ones(len(xb))])
    peaks = []; total = sum(r[3] for r in N); left = np.full(len(P), -99.)
    for f in range(len(F)):
        r = make(xp[gp % len(F) != f], xn[gn != f], f)
        for q in N:
            if q[0] == f: z = r.decision_function(q[5][:, USE]); peaks += [(k[0], q[2]) for k in places(q[4], z, q[5], -2.)]
        m = gp % len(F) == f; z = r.decision_function(xp[m][:, USE]); np.maximum.at(left, gp[m], z)
    LIMS = []
    for name, ok in (("clean and with losses", lambda k: True), ("with losses only", lambda k: k < 1)):
        n = sum(q[3] for q in N if ok(q[2])); s = np.sort([k[0] for k in peaks if ok(k[1])])[::-1]; LIMS.append(float(s[int(n/2e6)])); print("code and tables,", name, n, "values | best scores", s[:25].round(2).tolist(), "| limit", round(LIMS[-1], 3))
    pickle.dump(([make(xp, xn, k) for k in range(3)], LIMS), open(W+"/rule.pkl", "wb"))
    for part, r0, r1 in (("icons", 0, len(P0)), ("photographs and numbered colours", len(P0), len(P))):
        print(part)
        for s0 in sorted({q[0] for q in P[r0:r1]}):
            for lo, hi in ((1, 1.1), (.9, 1), (.7, .9), (.4, .7)):
                g = [[left[j] > LIMS[lo < 1] for j, q in enumerate(P) if r0 <= j < r1 and q[0] == s0 and lo <= q[3] < hi and q[1] == p] for p in (4, 3, 2, 1)]; print("  %3d pixels, likeness %.1f to %.1f: found at 4, 3, 2, 1 values a pixel:" % (s0, lo, min(hi, 1)), " ".join("%d/%d" % (sum(k), len(k)) for k in g))
