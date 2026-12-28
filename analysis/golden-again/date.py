"""date.py OUT [made] : the time of every AppReadiness record, read twice: in the record's head (+16) and in its list of values (+130). All bytes that the format and the public names fix are held; both times, both numbers, length, template, event, process stay free.
Prints the upper bytes of the times (year and month), spreads, controls. Security, activity and all text are neither printed nor kept. "made": the same on made-up records."""
import sys, os, glob; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import numpy as np, datetime; from place_t import KNOWN
OUT = sys.argv[1]; q = np.load(OUT+"/filter.npz"); G, K, SHF = q["g"], q["K"], float(q["shift"]); kern = lambda d: np.interp(np.abs(d), G, K); LO, HI = 2., 250.5
FIX = {0: 42, 1: 42, 2: 0, 3: 0, 6: 0, 7: 0, 10: 0, 11: 0, 12: 0, 13: 0, 14: 0, 15: 0, 24: 15, 25: 1, 26: 1, 27: 0, 28: 12, 29: 1, 38: 18, 39: 0, 40: 0, 41: 0, -1: 0, -2: 0}
LIST = [(1, 4), (1, 4), (2, 6), (2, 6), (2, 0), (8, 21), (8, 17), (16, 0), (4, 8), (4, 8), (8, 10), (1, 4), (12, 19), (0, 0), (60, 1), (16, 15), (84, 1)]
for i, (s, t) in enumerate(LIST): FIX.update({42+4*i: s, 43+4*i: 0, 44+4*i: t, 45+4*i: 0})
FIX.update({113: 0, 112: 33, 120: 0, 121: 0}); FIX.update({183+i: b for i, b in enumerate(KNOWN)})
SECRET = range(171, 183)      # Security: solved with the rest, thrown away at once
B0, B1, F0, F1 = -40, 300, -28, 280; X = np.arange(F0, F1, 1/3); KN = kern(X[:, None]-np.arange(B0, B1)[None]); FAR = np.r_[np.arange(B0-100, B0), np.arange(B1, B1+100)]; KF = kern(X[:, None]-FAR[None])
FARFIX = np.array([FIX.get(a, -1) for a in FAR])
def wave(y, p, k, R): s = (k+p+X)/R*4410; h = s.astype(int); q = s-h; return (y[h]*(1-q)+y[h+1]*q)-SHF
def solve(z, v, k, fix=FIX, pull=.03, rounds=6):
    far = np.where(FARFIX >= 0, FARFIX, np.nan_to_num(v[k+FAR])) ; g = np.nan_to_num(v[k+np.arange(B0, B1)]); kf = KF@far; r = z-kf; hold = np.zeros(B1-B0, bool); x = np.clip(g, 0, 255.)
    for a, b in fix.items():
        if B0 <= a < B1: hold[a-B0] = True; x[a-B0] = b
    e_ = np.arange(B0, B1); wt = np.where((e_ < 0) | (e_ > 285), .2, pull); use = (z > LO) & (z < HI)
    for _ in range(rounds):
        A = KN[use]; H = A.T@A+np.diag(wt**2); b = A.T@r[use]+wt**2*g; st = np.zeros(len(x), int)
        for _ in range(60):
            fr = ~hold & (st == 0); x = np.where(hold, x, np.where(st > 0, 255., np.where(st < 0, 0., x))); x[fr] = np.linalg.solve(H[np.ix_(fr, fr)], b[fr]-H[np.ix_(fr, ~fr)]@x[~fr]); gr = H@x-b
            new = np.where(fr, np.where(x < 0, -1, np.where(x > 255, 1, 0)), np.where((st < 0) & (gr < 0) | (st > 0) & (gr > 0), 0, st)); new[hold] = 0
            if (new == st).all(): break
            st = new
        m = KN@x+kf; u = ((z > LO) & (z < HI)) | ((z <= LO) & (m > LO+.3)) | ((z >= HI) & (m < HI-1))
        if (u == use).all(): break
        use = u
    e = np.where(use, m-z, 0); return x, np.sqrt((e**2).mean())
def take(x):      # only format fields leave this function
    c = lambda a, n: x[a-B0:a-B0+n]; return np.r_[c(4, 2), c(8, 2), c(16, 8), c(114, 2), c(116, 2), c(118, 2), c(122, 8), c(130, 8), c(162, 3), c(170, 1)]
COL = dict(length=0, number=2, head=4, level=12, task=14, event=16, keys=18, time=26, own=34, version=37)
if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[2] == "made":
    sys.argv = [sys.argv[0], OUT]; import reread as rr; rng = np.random.default_rng(3); R = 171.474; rr.f.R = R; E = []; Q = []
    for t in range(120):
        n = 1000; b = np.zeros(n); b[::2] = rng.integers(97, 123, n//2)*(rng.random(n//2) < .8); k = 330; b[k:k+345] = 0
        for a, c in FIX.items(): b[k+a] = c
        T, U = rng.integers(0, 256, (2, 8)); b[k-4:k] = 64, 3, 0, 0; b[k+4:k+6] = 64, 3; b[k+8] = rng.integers(1, 256); b[k+16:k+24] = T; b[k+130:k+138] = U; b[k+30:k+38] = rng.integers(0, 256, 8); b[k+114:k+120] = rng.integers(0, 5, 6); b[k+129] = 128; b[k+154:k+156] = rng.integers(0, 256, 2); b[k+158:k+160] = rng.integers(0, 256, 2); b[k+162] = b[k+8]; b[k+171:k+183] = rng.integers(0, 40, 12)
        s = np.arange(int(n/R*4410)-2)/4410*R; y = np.empty(len(s))
        for i in range(0, len(s), 2000): y[i:i+2000] = kern(s[i:i+2000, None]-np.arange(n)[None])@b
        y = np.clip(y, .0, 256)+SHF+rng.normal(size=len(y))*.5; v, m, m0 = rr.f.read(y, 0.); x, e = solve(wave(y, 0., k, R), v, k); o = take(x); E.append(np.r_[o[4:12]-T, o[26:34]-U]); Q.append(np.r_[v[k+16:k+24]-T, v[k+130:k+138]-U])
    E = np.array(E); Q = np.array(Q); print("120 made-up records, noise 0.5: error of the time bytes, lowest first")
    for nm, D in (("plain reading", Q), ("bytes held", E)):
        for c, s in (("head +16 ", slice(0, 8)), ("list +130", slice(8, 16))): print("  %-14s %s median size %s mean %s" % (nm, c, np.median(abs(D[:, s]), 0).round(1), D[:, s].mean(0).round(1)))
    sys.exit()
if __name__ == "__main__":
    from head import find
    O = []; meta = []; BL = []; DE = []
    for f in sorted(glob.glob(OUT+"/fit_*.npz")):
        q = np.load(f); v = q["v"]; w = np.nan_to_num(v, nan=300.); y = q["y"].astype("f8"); R = float(q["R"]); p = float(q["p"])
        for k, e in find(v):
            if k < 150 or k+420 > len(v): continue
            fit = np.sqrt(((w[k+183:k+343]-KNOWN)**2).mean())
            if fit > 4: continue
            best = min(((solve(wave(y, p+d, k, R), v, k)[1], d) for d in (-.08, -.04, 0, .04, .08))); best = min([best]+[(solve(wave(y, p+best[1]+d, k, R), v, k)[1], best[1]+d) for d in (-.02, .02)]); z = wave(y, p+best[1], k, R); x, r = solve(z, v, k); O.append(take(x)); meta.append((int(f[-9:-4]), k, fit, r, best[1]))
            c = []
            for a in (243, 251): F2 = {i: b for i, b in FIX.items() if not a <= i < a+8}; x2, _ = solve(z, v, k, F2); c.append(x2[a-B0:a-B0+8]-KNOWN[a-183:a-175])
            BL.append(np.concatenate(c)); c = []
            for a in (16, 130):
                for D in (207, 208, 209, 210, 211): F2 = dict(FIX); F2[a+6] = D; F2[a+7] = 1; c.append(solve(z, v, k, F2)[1]**2)
            DE.append(c)
    O = np.array(O); M = np.array(meta); BL = np.array(BL); DE = np.array(DE); np.savez(OUT+"/dates.npz", O=O, M=M, BL=BL, DE=DE); print("AppReadiness records (Operational) solved: %d; misfit median %.2f, 90%% %.2f" % (len(O), np.median(M[:, 3]), np.percentile(M[:, 3], 90))); ok = M[:, 3] < 1.2; O = O[ok]; BL = BL[ok]; DE = DE[ok]; print("used (misfit under 1.2): %d" % len(O))
    for nm, c in (("head +16", 4), ("list +130", 26)):
        T = O[:, c:c+8]; print(nm); print("   four lowest bytes, percentiles 2, 50, 98:", np.percentile(T[:, :4], [2, 50, 98]).round(0), "(even spread: 5, 128, 250)"); 
        for b in (4, 5, 6, 7): print("   byte %d: percentiles 5 25 50 75 95: %s; share within 3 of the median %.2f" % (b+16, np.percentile(T[:, b], [5, 25, 50, 75, 95]).round(1), (abs(T[:, b]-np.median(T[:, b])) < 3).mean()))
    for b in (5, 6, 7): d = O[:, 26+b]-O[:, 4+b]; print("byte %d, list less head: median %.2f, within 3: %.2f; within 3 when the pairs are shuffled: %.2f" % (b+16, np.median(d), (abs(d) < 3).mean(), (abs(O[:, 26+b]-np.random.default_rng(1).permutation(O[:, 4+b])) < 3).mean()))
    t = KNOWN[60:76]; print("blind control: the 16-byte number read as if unknown. true bytes %s" % t.astype(int)); print("   median error %s" % np.median(BL, 0).round(2)); print("   median size  %s" % np.median(abs(BL), 0).round(2)); print("   whole range 5 to 95%%: %s" % (np.percentile(BL, 95, 0)-np.percentile(BL, 5, 0)).round(1))
    for i, nm in enumerate(("head +16", "list +130")): d = DE[:, 5*i:5*i+5]; print("%s: mean squared misfit with byte 22 held at 207 208 209 210 211: %s; best in %s records" % (nm, d.mean(0).round(4), np.bincount(d.argmin(1), minlength=5)))
