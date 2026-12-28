"""verdict.py NAME : M6 and M4 for the sounds read by follow.py, then the groups again from those that have a clock. Writes verdict-NAME.tsv (each sound) and prints the counts by soundtrack and by ladder of notes."""
import sys, pickle
from records import *
from collections import Counter
V = pickle.load(open(f"{W}/values.pkl", "rb")); like, rev = pickle.load(open(f"{W}/pairs.pkl", "rb")); keep = []; o = open(f"{H}/verdict-{sys.argv[1]}.tsv", "w"); o.write("track\tside\tstart\tlength\trate\tsemitones\trest_swing\trest_ratio\teighths\tother_periods\tclock\tfile\n"); C = []
for i, (k, c, a, d, r, v) in enumerate(V):
    x = np.array(load(k)[int((a+.004)*SR):int((a+d-.004)*SR), "LR".index(c)], float); g = rest(x, r, 2300 if k[:2] == "BR" else 15000); e, u = eighths(v); q = 4990 <= r <= 21050; f = q and e[2] < -6; C.append((k, a, d, r, q, f)); keep += [i] if q else []
    o.write(f"{k}\t{c}\t{a:.3f}\t{d:.3f}\t{r:.2f}\t{12*np.log2(SR/r):.3f}\t{g[0]:.3f}\t{g[1]:.1f}\t{e[2]:.1f}\t{u:.1f}\t{int(q)}\t{int(f)}\n")
print("M1", len(C), "| clock", len(keep), "| file", sum(c[5] for c in C)); print("by soundtrack (clock, file):", {k: (sum(c[4] for c in C if c[0] == k), sum(c[5] for c in C if c[0] == k)) for k in sorted({c[0] for c in C})})
st = np.array([12*np.log2(SR/c[3]) for c in C if c[4]]); print("place between quarter semitones under 44,100, in 25 steps of 0.01:", np.histogram((st+.005) % .25, 25, (0, .25))[0]); print("place between semitones, 50 steps of .02:", np.histogram((st+.01) % 1, 50, (0, 1))[0])
F = (like >= .9) & (rev < .7); Z = (rev >= .9) & (like < .7); K = np.array(keep); s2 = 12*np.log2(SR/np.array([V[i][4] for i in keep])); iu = np.triu_indices(len(K), 1); d = np.abs(s2[:, None]-s2[None])[iu]; a = F[np.ix_(K, K)][iu]; b = Z[np.ix_(K, K)][iu]
print("pairs", len(d), "| same values step for step", int(a.sum()), "of them at another speed", int((a & (d > .3)).sum()), "| backwards", int(b.sum()), "| sounds with a copy at another speed", len(set(np.r_[iu[0][a & (d > .3)], iu[1][a & (d > .3)]])))
G = list(range(len(K)))
def root(i):
    while G[i] != i: i = G[i]
    return i
for i, j in zip(iu[0][a], iu[1][a]): G[root(i)] = root(j)
g = {}; [g.setdefault(root(i), []).append(i) for i in range(len(K))]; g = sorted(g.values(), key=lambda m: -len(m)); pickle.dump([[int(K[i]) for i in m] for m in g], open(f"{W}/groups.pkl", "wb")); print("samples (groups)", len(g), "| at two speeds or more", sum(np.ptp(s2[m]) > .3 for m in g))
for h, m in enumerate(g[:60]):
    s = sorted(s2[m]); c = [s[0]]; [c.append(q) for q in s if q-c[-1] > .1]; j = max(m, key=lambda i: len(V[K[i]][5])); w = V[K[j]]
    print(f"{h}: {len(m)} sounds, files {sum(C[K[i]][5] for i in m)}, {','.join(sorted({V[K[i]][0] for i in m}))}, longest {len(w[5])} values at {w[0]}{w[1]} {w[2]:.2f}, kurtosis {(w[5]**4).mean()/(w[5]**2).mean()**2:.1f}, eighths {eighths(w[5])[0][2]:.0f}: "+" ".join(f"{q:.2f}" for q in c))
