"""The published readings, after the gate was passed.   python -B readings.py FOLDER > readings.txt      also writes readings.tsv. No words are read out of ZUFCHO."""
from common import *; import torch; from clear import zufcho
from cases import speak, decoys, VOICES; from damage import damage, versions, cut
from score import ll, E, BK, C, K
W = Path(sys.argv[1]); assert "GATE PASSED" in (D / "gate.txt").read_text()
R = [("1a", "I will still love you"), ("1b", "will still love you"), ("1c", "Ella will still love you"), ("2", "pay attention"), ("3a", "is this getting"), ("3b", "is this getting to you"), ("4a", "and they can hear me"), ("4b", "and they can hear you"),
     ("5a", "Andy can hear you"), ("5b", "and the can hear you"), ("6", "Daisy King here"), ("7", "scanning hear you"), ("8a", "O H C F U Z"), ("8b", "Z U F C H O")]
snd = {}; V, _ = versions(zufcho())
for v in V: snd["ZUFCHO", v] = cut(V[v]); snd["backward", v] = cut(V[v])[::-1].copy()
for i, (k, t) in enumerate(R):
    q, s, g = speak(". ".join(t.split()) if k[0] == "8" else t, VOICES[i % 10], 15 + 10 * (i % 4)); q = q[:int(2.28 * SR)]; U, _ = versions(damage(q, 900 + i)[1])
    for v in U: snd[k, v] = cut(U[v])
print("sounds made", file=sys.stderr, flush=True)
X = {}
for name in (LET, PHO):
    m = load(name)
    for (a, v), y in snd.items(): X[name, a, v] = emit(m, y)
    del m
print("programs done", file=sys.stderr, flush=True)
rng = np.random.default_rng(777); seq = {}
for k, t in R: L = [t.lower()] + decoys(t.lower(), rng); p = ipa([l.upper() if k[0] == "8" else l for l in L]); seq[k] = {n: [ids(n, a, b) for a, b in zip(L, p)] for n in (LET, PHO)}
CELL = [(v, t, n) for v in ("ORIG", "REST") for t, n in (("letters", LET), ("phonemes", PHO))]; TG = ["ZUFCHO", "backward"] + [k for k, _ in R]; O = {}
for v, tag, n in CELL:
    for k, _ in R:
        b = np.mean([ll(n, E[n][f"{i}.{v}"], seq[k][n]) for i in BK], 0)
        for g in TG: s = ll(n, X[n, g, v], seq[k][n]) - b; assert np.isfinite(s).all(); O[g, k, v, tag] = (int((s[1:] >= s[0]).sum()), float((s[0] - s[1:].mean()) / s[1:].std()))
    print(v, tag, "done", file=sys.stderr, flush=True)
def table(g): return [(k, t, [O[g, k, v, tag] for v, tag, _ in CELL]) for k, t in R]
def verdict(g):  # the reading that is supported, or none
    q = sorted(((sum(z for _, z in c), k, all(r <= 1 for r, _ in c)) for k, _, c in table(g)), reverse=True); return q[0][1] if q[0][2] and len(q) > 1 else None, q
with open(D / "readings.tsv", "w") as f:
    f.write("sound\treading\t" + "\t".join(f"{v}_{t}_{w}" for v, t, _ in CELL for w in ("decoys_as_high", "spreads")) + "\tsum_of_spreads\n")
    for g in TG:
        for k, t, c in table(g): f.write("\t".join([g, k + " " + t] + [str(x) for r, z in c for x in (r, round(z, 2))] + [str(round(sum(z for _, z in c), 2))]) + "\n")
for g in ("ZUFCHO", "backward"):
    print(f"\n{g}: decoys of 1,000 that score as high (height in spreads of the decoys), for " + ", ".join(f"{v} {t}" for v, t, _ in CELL) + ", sum")
    for k, t, c in sorted(table(g), key=lambda q: -sum(z for _, z in q[2])): print("  ", k, t, *[f"{r} ({z:+.1f})" for r, z in c], round(sum(z for _, z in c), 1), sep="\t")
    print("  supported:", verdict(g)[0] or "none")
print("\nplanted readings: said by a made voice and damaged. Supported by the same rule, and first among the readings:")
w = [(k, all(r <= 1 for r, _ in [O[k, k, v, t] for v, t, _ in CELL]), verdict(k)[1][0][1]) for k, _ in R]
for k, a, b in w: print("  ", k, "top 0.1% in all four cells:", "yes" if a else "no " + str([O[k, k, v, t][0] for v, t, _ in CELL]), "| first:", b)
print("   supported and first:", sum(a and b == k for k, a, b in w), "of", len(R))
print("\nease: average certainty where a program hears a sound, number of such steps; share of the 47 known cases with a lower certainty"); low = 0
def ease(e, n): b = 0 if n == LET else VOC[n]["<pad>"]; i = e.argmax(1); h = i != b; return (float(np.exp(e.max(1)[h]).mean()) if h.any() else 0., int(h.sum()))
for v, tag, n in CELL:
    a = [ease(E[n][f"{c['id']}.{v}"], n) for c in K]; h = [q for q, c in zip(a, K) if c["kind"] == "human"]
    for g in ("ZUFCHO", "backward"): z = ease(X[n, g, v], n); u = np.mean([q[0] < z[0] for q in a]); low += g == "ZUFCHO" and u < .05; print("  ", v, tag, g, "%.3f, %d steps; above %.0f%% of known cases; known: middle %.3f, lowest %.3f, human middle %.3f; middle %d steps, fewest %d" % (*z, 100 * u, np.median([q[0] for q in a]), min(q[0] for q in a), np.median([q[0] for q in h]), np.median([q[1] for q in a]), min(q[1] for q in a)))
print("cells in which ZUFCHO lies below 95% of the known cases:", low, "->", "IMITATION MILDER THAN ZUFCHO" if low >= 2 else "comparable")
