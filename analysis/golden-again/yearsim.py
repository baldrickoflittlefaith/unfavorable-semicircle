"""yearsim.py OUT : what do the estimates of meanwave.py give if byte 22 IS 208, or IS 209? Artificial records made from GOLDEN's own, with real leftovers as noise. One record of each kind of copies."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import numpy as np, meanwave as mw; from meanwave import X, P, KM, S, Z, V, model, good, grp, n, at, solve
rng = np.random.default_rng(4); pick = [np.flatnonzero(grp == j)[0] for j in range(n)]; k = np.flatnonzero((X > 190) & (X < 334)); RES = [np.where(good[i, k], Z[i, k]-model[i, k], np.nan) for i in range(len(Z))]; RES = [r[np.isfinite(r) & (abs(r) < 6)] for r in RES]; RES = [r for r in RES if len(r) > 300]; print("records %d; noise: rms %.2f" % (n, np.sqrt(np.mean(np.concatenate(RES)**2))))
D = (207, 208, 209, 210); sol = {i: solve(i, {})[0] for i in pick}; Z0 = Z.copy()
def estimate(tag):
    T = {16: [], 130: []}; SS = {16: [], 130: []}
    for i in pick:
        x, _ = solve(i, {})
        for a in T: T[a].append(x[at(a+5):at(a+8)]); SS[a].append([solve(i, {a+6: d, a+7: 1})[1] for d in D])
    for a in T:
        t = np.array(T[a]); s = np.array(SS[a]); J = [rng.integers(0, n, n) for _ in range(400)]; low = lambda s: (lambda q: -q[1]/2/q[0])(np.polyfit(D, s.sum(0), 2)); print("%-14s place +%-3d bytes 21 to 23 %s, median of byte 22 %.2f +- %.2f; lowest point %.2f +- %.2f; misfit with 208 less 209: %+.0f +- %.0f" % (tag, a, np.median(t, 0).round(2), np.median(t[:, 1]), np.std([np.median(t[j, 1]) for j in J]), low(s), np.std([low(s[j]) for j in J]), (s[:, 1]-s[:, 2]).sum(), np.std([(s[j, 1]-s[j, 2]).sum() for j in J])), flush=True)
estimate("GOLDEN")
for true in (208, 209):
    for i in pick:
        x = sol[i].copy()
        for a in (16, 130): x[at(a+5)] = 161 if true == 208 else 160; x[at(a+6)] = true; x[at(a+7)] = 1
        w = np.clip(KM@x+S, -1, 256); m = 0; e = np.empty(len(X))
        while m < len(X): r = RES[rng.integers(len(RES))]; r = r[:len(X)-m]; e[m:m+len(r)] = r; m += len(r)
        Z[i] = w+e
    estimate("made, %d" % true)
