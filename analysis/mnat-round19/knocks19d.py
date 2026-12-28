"""Test 1d of CHECKS.txt: as knocks19c.py; the reach with each sound's own line.   PY -B knocks19d.py FDR.npy > knocks19d.txt"""
from knocks19c import *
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
    long = [j for j, x in enumerate(X) if len(x) > 1.2 * R]; breath = "FHSX6"
    for what, B in (("usual voice", clips), ("other voices", [("other", v) for v in voices(sys.argv[1])])):
        for lev in (0, -10, -20, -30, -40):
            n = m = 0; miss = []
            for c, t in B:
                j = long[rng.integers(len(long))]; x = X[j]; t = t[:len(x) - R // 10]; p = rng.integers(0, len(x) - len(t)); y = x.copy(); y[p:p + len(t)] += t / rms(t) * rms(x) * 10 ** (lev / 20); s = score(y, M, SD)[3]; a, b = p // H, (p + len(t)) // H + L; ok = s[a:b].max() > own[j]; n += ok; m += ok and c not in breath
                if not ok: miss.append(c[0])
            print("   %s at %d dB: found %d of %d%s | missed %s" % (what, lev, n, len(B), ", of the 62 with pitch %d" % m if what[0] == "u" else "", "".join(miss)), flush=True)
