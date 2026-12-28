"""The beat of each soundtrack from the distances between equal notes (same sample, pitch and side), so that it does not matter where in the sound a sample was cut.
python -B beat.py NOTES.tsv ...   windows of 20 s every 10 s; coherence = |mean exp(2 pi i gap/beat)| over gaps under 8 s, 1 = all gaps whole beats. Control: gaps drawn from the same range at random, 200 times."""
import sys, csv, collections, numpy as np
U = 1 / np.arange(1 / .65, 1 / .36, .0015); rg = np.random.default_rng(1)
def gaps(f, a, b, need=1.5, mx=8.):
    d = collections.defaultdict(list); [d[r["side"], r["sample"], r["semitone"]].append(float(r["seconds"])) for r in csv.DictReader(open(f), delimiter="\t") if a <= float(r["seconds"]) < b and float(r["times_backwards"]) >= need]
    o = []
    for t in d.values(): t = np.sort(t); g = (t[None] - t[:, None]); g = g[(g > .15) & (g < mx)]; o += list(g[:60])
    return np.array(o)
def coh(g): return np.cos(2 * np.pi * g[None] / U[:, None]).mean(1) if len(g) else np.zeros(len(U))
if __name__ == "__main__":
    for f in sys.argv[1:]:
        print(f.split("/")[-1]); o = []
        for a in list(range(0, 170, 10)) + ["all"]:
            g = gaps(f, *((a, a + 20) if a != "all" else (0, 999)))
            if len(g) < 15: o.append("%s: few" % a); continue
            c = coh(g); i = np.argsort(-c); k = [i[0]]; [k.append(j) for j in i if len(k) < 3 and all(abs(U[j] / U[q] - 1) > .02 for q in k)]; m = max(coh(rg.uniform(.15, 8, len(g))).max() for _ in range(100)); o.append("%s s: n %d, %s; chance %.2f" % (a, len(g), " ".join("%.4f(%.2f)" % (U[j], c[j]) for j in k), m))
        print("\n".join("  " + x for x in o), flush=True)
