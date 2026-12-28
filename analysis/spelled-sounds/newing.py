"""newing.py : BELT and BROTHER as rows of samples, from the cuts and groups of analysis/sn-samples/ (tests in CHECKS.txt)."""
import numpy as np, collections
rng = np.random.default_rng(1)
for s in ("BE", "BR"):
    D = collections.defaultdict(list); allg = collections.Counter(); dur = collections.Counter()
    for l in open(f"analysis/sn-samples/sounds-{s}.tsv"):
        t, sd, a, d, g, v = l.rstrip("\n").split("\t"); D[t, sd].append((float(a), float(d), g)); allg[g] += 1; dur[g] += float(d)
    N = sum(allg.values()); T = sum(dur.values()); kinds = [g for g in allg if g.lstrip("-").isdigit() and int(g) >= 0]; k = sum(allg[g] for g in kinds)
    print(s, len(D), "sides,", N, "sounds,", "%.0f s; in no group: %s" % (T, {g: allg[g] for g in allg if g not in kinds}), "| groups %d, used once %d, 3 times or more %d; the 60 commonest cover %.2f of the grouped sounds and %.2f of the time" % (len(kinds), sum(allg[g] == 1 for g in kinds), sum(allg[g] > 2 for g in kinds), sum(c for _, c in collections.Counter({g: allg[g] for g in kinds}).most_common(60))/k, sum(dur[g] for g, _ in collections.Counter({g: allg[g] for g in kinds}).most_common(60))/T))
    for (t, sd), r in sorted(D.items()):
        a = np.array([x[0] for x in r]); d = np.array([x[1] for x in r]); best = (0, 0, 0); w = .01
        def grid(a, P):
            z = np.exp(2j*np.pi*a/P); return abs(z.mean())
        Ps = np.exp(np.arange(np.log(.06), np.log(1.5), .00015)); v = np.array([grid(a, P) for P in Ps]); j = np.array([grid(a+rng.uniform(-.1, .1, len(a)), P) for P in Ps[::7]]); i = v.argmax(); gr = [x[2] for x in r if x[2] in allg and x[2].isdigit()]; c = collections.Counter(gr)
        print("  %s %s: %d sounds, length 10/50/90 %% %s; best step %.4f s, in step %.2f (moved at random: %.2f); kinds here %d, commonest %.2f" % (t, sd, len(r), np.round(np.percentile(d, [10, 50, 90]), 3), Ps[i], v[i], j.max(), len(c), max(c.values())/max(1, len(gr)) if c else 0))
