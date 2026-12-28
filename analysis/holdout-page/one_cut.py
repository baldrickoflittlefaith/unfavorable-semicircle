"""one_cut.py LETTERS.npz KEY.npy KINDS.npz BYTES.npz [ours] : was every noise cut from ONE run of 5,000 values a second, in the order a..z A..Z, space?
Corrects a sign in analysis/holdout-file/order.py and order4.py. A noise begins in its average at pad - of, where of is its offset from the least-squares fit of the distances between copies. The place of a value counted from the first sample of the noise is therefore place + of; both programs used place - of.
Written after the corrected places had been seen to fit for the letters (scratch program, 24 December 2026), so it describes; the wave test in join_wave.py is the separate check."""
import sys, re, numpy as np
d = np.load(sys.argv[1]); key = np.load(sys.argv[2], allow_pickle=True).item(); lab = np.load(sys.argv[3])["lab"]; place = np.load(sys.argv[4])["place"]; OURS = len(sys.argv) > 5
n = len(d["avg"]); G = [g for g in range(min(n, len(place))) if d["n"][g] >= (2 if OURS else 1)]; pos = d["pos"]; lab = lab[:len(pos)]; wrap = lambda x, p: (x+p/2) % p-p/2
D = np.diff(pos); ok = np.isfinite(D); a, c, D = lab[:-1][ok], lab[1:][ok], D[ok]; r = np.arange(len(D)); X = np.zeros((len(D)+1, 2*n)); X[r, a] = 1; X[r, n+c] += 1; X[r, n+a] -= 1; X[-1, n:] = 1
s = np.linalg.lstsq(X, np.r_[D, 0], rcond=None)[0]; L, of = s[:n], s[n:]; AL = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ "
num = {g: (g if OURS else AL.index(key[g])) for g in G}; nm = {g: ("%d" % g if OURS else key[g]) for g in G}; first = min(G, key=num.get)
for sign, word in ((-1, "place - of, as in order.py"), (1, "place + of, corrected")):
    best = []
    for f in np.arange(.1, .25, .001) if sign > 0 else np.arange(0, 1, .005):
        for q in np.arange(0, 1, .05):
            e = np.array([wrap(place[g]*8.82/24+sign*of[g]-place[first]*8.82/24-sign*of[first]+np.floor(num[g]*(44106+f)+q), 8.82) for g in G]); e -= np.median(e); best.append((np.sqrt(np.mean(np.clip(e, -1.5, 1.5)**2)), f, q))
    b = min(best); f, q = b[1:]; e = {g: wrap(place[g]*8.82/24+sign*of[g]-place[first]*8.82/24-sign*of[first]+np.floor(num[g]*(44106+f)+q), 8.82) for g in G}; m = np.median(list(e.values())); good = [x for x in best if x[0] < b[0]+.002]
    print("\n%s. Length of a noise 44,106 + %.3f samples (as good: %.3f to %.3f). Miss of the start of each noise in samples of 44,100, on a circle of one value (8.82)" % (word, f, min(x[1] for x in good), max(x[1] for x in good)))
    print("  ".join("%s %+.2f" % (repr(nm[g]) if nm[g] == " " else nm[g], e[g]-m) for g in sorted(G, key=num.get))); v = np.array([abs(e[g]-m) for g in G]); print("within 0.3 sample: %d of %d; largest miss %.2f. By luck each has a chance of 0.07" % ((v < .3).sum(), len(v), v.max()))
if OURS: sys.exit()
P = 35.28; quiet = {}
for m in re.finditer(r"^'(.)'\s+\[([^\]]+)\]", open("analysis/holdout-file/numbers_test.txt").read(), re.M):
    t = np.array([float(v) for v in m[2].split()]); z = np.flatnonzero(t > .985)
    if len(z) == 1: quiet[m[1]] = int(z[0])
I = {key[g]: g for g in G}; print("\nThe same on a circle of a whole group of four values (35.28), for the %d noises with one quiet half" % len(quiet))
o = {k: wrap(place[I[k]]*8.82/24+h*8.82+of[I[k]]+np.floor(AL.index(k)*(44106+f)+q), P) for k, h in quiet.items()}; m = o["e"]; o = {k: wrap(v-m, P) for k, v in o.items()}; print("  ".join("%s %+.2f" % (k, o[k]) for k in sorted(o, key=AL.index)))

cut = {m[1]: int(m[2]) for m in re.finditer(r"^'(.)'.*?\| cut (\d)", open("analysis/holdout-file/numbers_test.txt").read(), re.M)}; P = 17.64
raw = {key[g]: place[g]*8.82/24+cut[key[g]]*8.82+of[g] for g in G}; o = {k: wrap(raw[k]+np.floor(AL.index(k)*(44106+f)+q), P) for k in raw}; m = np.median([wrap(v-o["e"], P) for v in o.values()])+o["e"]; o = {k: wrap(v-m, P) for k, v in o.items()}
print("\nThe same on a circle of two values (17.64), with the pairs of numbers_test.txt, all 34"); print("  ".join("%s %+.2f" % (repr(k) if k == " " else k, o[k]) for k in sorted(o, key=AL.index))); v = np.abs(list(o.values())); print("within 0.3 sample: %d of 34. By luck each 0.034" % (v < .3).sum())
g0 = np.random.default_rng(2); nmz = list(raw); h = []
for _ in range(10000): z = g0.permutation(len(nmz)); w = np.array([wrap(raw[nmz[a]]+np.floor(AL.index(nmz[b])*(44106+f)+q)-m, P) for a, b in enumerate(z)]); h.append((abs(w) < .3).sum())
print("10,000 random orders of the same noises on the same numbers: at most %d of 34" % max(h))
print("numbers from -20 to 120 at which the space fits within 0.3 sample: " + "  ".join("%d (%+.2f)" % (k, w) for k in range(-20, 121) for w in [wrap(raw[" "]+np.floor(k*(44106+f)+q)-m, P)] if abs(w) < .3))
