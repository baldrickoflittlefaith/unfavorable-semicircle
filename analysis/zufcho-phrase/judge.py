"""Bounds, false finds, control and finds (CHECKS.txt).   python -B judge.py FOLDER_OF_SCAN > judge.txt   writes finds.tsv"""
import sys, numpy as np
from pathlib import Path
D = Path(__file__).resolve().parent; F = sorted(Path(sys.argv[1]).glob("*.tsv")); rng = np.random.default_rng(1); T = {}; H = {}; N = {}; cut = 0
for f in F:
    l = f.read_text().split("\n"); h = l[0].split("\t"); H[f.stem] = [float(v) / 3600 for v in h[1:4]]; N[f.stem] = h[5]; cut += int(h[4]); T[f.stem] = [r.split("\t") for r in l[1:] if r]
ids = sorted(T); half = set(np.array(ids)[rng.permutation(len(ids))[:len(ids) // 2]]); hrs = lambda s: sum(sum(H[i]) for i in s); own = lambda i: "ZUFCHO" in N[i]
print("%d soundtracks, %.1f h of sides with sound: left %.1f, right %.1f, difference %.1f. Places left without the wave stage (blocks with more than 40): %d blocks" % (len(ids), hrs(ids), *(sum(H[i][k] for i in ids) for k in range(3)), cut))
def tops(name, S, col, kinds=None): return sorted(((float(r[col]), i, r) for i in S for r in T[i] if r[1] == name and not own(i)), key=lambda a: -a[0])
B = {}
for col, w in ((2, "shape"), (8, "wave")):
    m = {n: tops(n, half, col)[0][0] for n in ("espeak", "order")}; B[col] = 1.05 * max(m.values()); print("%s: highest decoy value in the half used for the bound (%.1f h): sentence %.3f, other order %.3f; bound %.3f" % (w, hrs(half), m["espeak"], m["order"], B[col]))
    for n in ("espeak", "order"): q = tops(n, set(ids) - half, col); print("   other half (%.1f h): %s, highest %.3f; above the bound: %d" % (hrs(set(ids) - half), n, q[0][0], sum(a[0] >= B[col] for a in q)))
C = [l.split("\t") for l in (D / "control.tsv").read_text().split("\n")[1:] if l]; ok = lambda r: float(r[8]) >= B[2] or float(r[9]) >= B[8]
print("control: found of planted, at 0, 6, 12 dB under"); G = lambda k, d, rv=None: [r for r in C if r[7] == "phrase" and r[1] in k and int(r[5]) == d and (rv is None or int(r[3]) == rv)]
for n, a in (("all", (("speed", "tempo", "pitch"),)), ("speed, forwards", ("speed", 0)), ("speed, backwards", ("speed", 1)), ("tempo alone", (("tempo",),)), ("pitch alone", (("pitch",),))):
    k = a[0] if isinstance(a[0], tuple) else (a[0],); rv = a[1] if len(a) > 1 else None; g = [G(k, d, rv) for d in (0, 6, 12)]; print("   %-18s" % n, ", ".join("%d of %d" % (sum(map(ok, q)), len(q)) for q in g), "| by shape alone", ", ".join(str(sum(float(r[8]) >= B[2] for r in q)) for q in g), "| by wave alone", ", ".join(str(sum(float(r[9]) >= B[8] for r in q)) for q in g))
q = [r for r in C if r[7] == "clean"]; print("   undistorted sentence sought with its distorted version, 6 dB under: %d of %d; speed only %d of %d" % (sum(map(ok, q)), len(q), sum(ok(r) for r in q if r[1] == "speed"), sum(r[1] == "speed" for r in q)))
for h in range(10): print("   soundtrack %d: %s" % (h, ", ".join("%d of %d" % (sum(ok(r) for r in G(("speed", "tempo", "pitch"), d) if int(r[0]) == h), 10) for d in (0, 6, 12))))
if (D / "parts.tsv").exists():
    Q = [l.split("\t") for l in (D / "parts.tsv").read_text().split("\n")[1:] if l]; okp = lambda r: float(r[6]) >= B[2] or float(r[7]) >= B[8]
    for d in sorted({r[1] for r in Q}): print("   part of %s s: %s" % (d, "; ".join("%d dB: normal speed %d of %d, other speeds %d of %d" % (b, *(v for sp in (1, 0) for v in (lambda g: (sum(map(okp, g)), len(g)))([r for r in Q if r[1] == d and int(r[5]) == b and (r[3] == "1.000") == bool(sp)]))) for b in (0, 6))))
fo = open(D / "finds.tsv", "w"); print("id\tside\ttemplate\tshape\tstart\tkind\tpitch\ttempo\tbackwards\twave\texact\tfile", file=fo); n = {}
for i in ids:
    for r in T[i]:
        if float(r[2]) >= B[2] or float(r[8]) >= B[8]: print(i, *r, N[i], sep="\t", file=fo); n.setdefault((r[1], own(i)), []).append((i, r))
print("finds above a bound:", {k: (len(v), len({i for i, _ in v})) for k, v in n.items()}, "(template, a ZUFCHO file): places, soundtracks")
print("highest values outside ZUFCHO's own files:")
for nme in ("phrase", "espeak", "order"):
    for col, w in ((2, "shape"), (8, "wave")): print("   %s %s: %s" % (nme, w, "; ".join("%.3f %s %s %s s x%s%s" % (v, N[i].split("/")[-1][:34], "LRD"[int(r[0])], r[3], r[9] if col == 8 else r[5], " backwards" if r[7] == "1" else "") for v, i, r in tops(nme, ids, col)[:6])))
for i in ids:
    if own(i): print("own file", N[i].split("/")[-1], [(r[0], r[2], r[3], r[4], r[5], r[8], r[9]) for r in T[i] if r[1] == "phrase"][:3])
