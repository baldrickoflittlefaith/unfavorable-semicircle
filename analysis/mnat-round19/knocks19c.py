"""Test 1c of CHECKS.txt: as knocks19b.py, with the standing part of each sound taken out.   PY -B knocks19c.py FDR.npy > knocks19c.txt"""
from knocks19b import *
AT = {}
for i, f in enumerate(F0): k = K[(K * f >= 150) & (K * f <= 1700)][:12]; AT[i] = (np.rint(k * f * NF / R).astype(int), np.rint((k + .5) * f * NF / R).astype(int))
def rows(x, want=False):
    Z = stft(x, R, "hann", N2, N2 - H, NF, boundary="zeros")[2]; P = np.abs(Z) ** 2; e = np.sqrt(P) / (np.sqrt(uniform_filter1d(P, 103, axis=0)) + 1e-7); l = 10 * np.log10(P[38:436].sum(0) + 1e-14); bad = l > median_filter(l, 51) + 10; bad = maximum_filter1d(bad.astype(int), 5) > 0; bad |= l < -110
    g = e[:, ~bad].mean(1) if (~bad).sum() > 20 else np.ones(len(e)); 
    if want: return g
    e = e / (g[:, None] + .1); h = np.stack([e[a].mean(0) - e[b].mean(0) for a, b in AT.values()], 1).astype("f4"); return h, bad
import knocks19b; knocks19b.rows = rows
if __name__ == "__main__":
    rng = np.random.default_rng(21); S = seasons(); K12 = list(S["12"].values()); X = [dec(D + f) for f, _ in K12]; name = [f[-15:-4] for f, _ in K12]
    q = [rows(noise_like(x, rng)) for x in X for _ in range(2)]; h = np.concatenate([a[~b] for a, b in q]); M, SD = h.mean(0), h.std(0); nn = [max(score(noise_like(x, rng), M, SD)[0] for _ in range(20)) for x in X]; dd = [max(score(disorder(x, rng), M, SD)[0] for _ in range(20)) for x in X]; line = max(nn + dd); print("highest of 20 for each sound: made noise, middle %.2f, highest %.2f; disordered copies, middle %.2f, highest %.2f | LINE %.2f" % (np.median(nn), max(nn), np.median(dd), max(dd), line), flush=True)
    c2 = collections.defaultdict(list); clips = []
    for s in ("05", "07", "11", "13", "03", "14"):
        for f, t in S[s].values():
            if t in CH and len(t) == 1 and len(c2[t]) < 2: c2[t].append(f)
    for c in CH:
        for f in c2[c]: x = dec(D + f); e = np.convolve(x ** 2, np.ones(800) / 800, "same"); i = np.flatnonzero(e > e.max() * .003); clips.append((c, x[i[0]:i[-1] + 1]))
    real = [score(x, M, SD) for x in X]; own = [max(a, b) for a, b in zip(nn, dd)]; print("REAL SOUNDS over the line: %d; over the 40 made from themselves: %d (chance: %.1f)" % (sum(r[0] > line for r in real), sum(r[0] > o for r, o in zip(real, own)), len(X) / 41))
    for j in np.argsort([-r[0] for r in real])[:8]: v, t, p, s, b = real[j]; print("   %s V %.2f at %.2f s, pitch %.0f to %.0f Hz | own highest %.2f" % (name[j], v, t, p.min(), p.max(), own[j]))
    print("   the three of round 17:", " ".join("%s %.2f/%.2f" % (n, real[name.index(n)][0], own[name.index(n)]) for n in ("H0u8XbEboVc", "gHXnKUz8tm4", "GgrxBfpTDVs") if n in name), flush=True)
    G = np.array([rows(x, True) for x in X]); g = G.mean(0) / G.mean(0)[38:436].mean(); f = np.arange(len(g)) * R / NF; top = [i for i in range(26, 436) if g[i] == g[i - 8:i + 9].max()]; print("STANDING PART, all 33 together: highest places", "; ".join("%.0f Hz %.2f (in %d of 33)" % (f[i], g[i], (G[:, i] > 1.1 * np.median(G[:, 26:436], 1)).sum()) for i in sorted(sorted(top, key=lambda i: -g[i])[:10])), flush=True)
    long = [j for j, x in enumerate(X) if len(x) > 1.2 * R]; breath = "FHSX6"
    for what, B in (("usual voice", clips), ("other voices", [("other", v) for v in voices(sys.argv[1])])):
        for lev in (10, 0, -10, -20, -30):
            n = m = 0; miss = []
            for c, t in B:
                j = long[rng.integers(len(long))]; x = X[j]; t = t[:len(x) - R // 10]; p = rng.integers(0, len(x) - len(t)); y = x.copy(); y[p:p + len(t)] += t / rms(t) * rms(x) * 10 ** (lev / 20); s = score(y, M, SD)[3]; a, b = p // H, (p + len(t)) // H + L; ok = s[a:b].max() > line; n += ok; m += ok and c not in breath
                if not ok: miss.append(c[0])
            print("   %s at %d dB: found %d of %d%s | missed %s" % (what, lev, n, len(B), ", of the 62 with pitch %d" % m if what[0] == "u" else "", "".join(miss)), flush=True)
