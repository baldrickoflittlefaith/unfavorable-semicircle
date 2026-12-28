"""Applies the pass mark in CHECKS.txt to search.py's output: rows, finer detail, plain overlay.   python3 -I judge.py > result.txt"""
import sys, collections; from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(H)); import search as S
R = collections.defaultdict(dict); K = [("whole", "bright"), ("whole", "edge"), ("parts", "bright"), ("parts", "edge")]
for f in sorted((H / "work").glob("main-?.tsv")):
    for l in open(f): v = l.rstrip("\n").split("\t"); R[v[0], v[1]][v[2], v[3]] = (float(v[4]), float(v[5]), int(v[6]), float(v[7]), float(v[8]), int(v[9]), v[10])
ctl = [n for n in S.names if n not in ("LOCK", "LOCK-2022", "BROTHER") and not n.startswith("known")]; print(len(ctl), "controls,", len(R), "pairs")


def row(main, rivals, extra):
    """Spreads above the row's middle; the middle and spread come from the rivals only."""
    g = {n: R[(main, n) if (main, n) in R else (n, main)] for n in rivals + extra}; z = collections.defaultdict(dict)
    for k in K:
        v = np.array([g[n][k][0] for n in rivals]); m = np.median(v); sd = 1.48 * np.median(abs(v - m))
        for n in g: z[n][k] = (g[n][k][0] - m) / sd
    return g, z


def show(main, rivals, name):
    g, z = row(main, rivals, [name] if name not in rivals else []); best = {n: max(z[n], key=z[n].get) for n in g}; o = sorted(g, key=lambda n: -z[n][best[n]])
    print(f"\n{main}'s row, with {name}: combined place {o.index(name) + 1} of {len(o)}")
    for k in K: v = sorted(g, key=lambda n: -g[n][k][0]); c = next(n for n in v if n != name); print(f"  {k[0]:5} {k[1]:6}: {g[name][k][0]:.3f} place {v.index(name) + 1:2}; best other {c} {g[c][k][0]:.3f}; middle {np.median([g[n][k][0] for n in rivals]):.3f}")
    for n in o[:5] + ([name] if name not in o[:5] else []): k = best[n]; r = g[n][k]; print(f"    {n:20} combined {z[n][k]:5.2f} by {k[0]} {k[1]}: {r[0]:.3f}, size {r[1]:.2f}, turn {r[2] % 4 * 90}{' mirrored' if r[2] > 3 else ''}, centre at {r[3]:.2f}, {r[4]:.2f}, {'same' if r[5] > 0 else 'reversed'} {r[6]}")
    return g, best


def place(A, B, cx, cy, ry0, ry1, rx0, rx1):
    """Likeness of B (centre at cx, cy) with A inside the box, and how much of the box is covered."""
    y, x = round(cy - B.shape[0] / 2), round(cx - B.shape[1] / 2); y0, y1, x0, x1 = max(ry0, y, 0), min(ry1, y + B.shape[0], A.shape[0]), max(rx0, x, 0), min(rx1, x + B.shape[1], A.shape[1])
    if y1 - y0 < 8 or x1 - x0 < 8: return 0, 0
    a, b = A[y0:y1, x0:x1], B[y0 - y:y1 - y, x0 - x:x1 - x]; a, b = a - a.mean(), b - b.mean(); d = np.sqrt((a * a).mean() * (b * b).mean()); return (float((a * b).mean() / d) if d > 1e-6 else 0), (y1 - y0) * (x1 - x0)


def fine(n, l): a = S.small(S.GREY[n], l); v = np.sqrt(np.maximum(S.blur(a, 2.5), 0)) - np.sqrt(np.maximum(S.blur(a, 10), 0)); return v / max(v.std(), 1e-6)


def detail(a, b, r):
    """Best likeness of the finer detail, either sign, within 4% of the place and size that the search gave."""
    _, s, o, cx, cy, _, who = r; la = 250 / np.sqrt(s); A = fine(a, la); best = (0, 0, 0, 0)
    for t in np.arange(-4, 5) / 100:
        B = S.turn(fine(b, la * s * (1 + t)), o); reg = (0, A.shape[0], 0, A.shape[1])
        if who:
            w, i = who.split(":"); P = S.pieces(A if w == "first" else B)[int(i)]; y, x, h, q = P
            if w == "second": y += round(cy * la - B.shape[0] / 2); x += round(cx * la - B.shape[1] / 2)
            reg = (y, y + h, x, x + q)
        for dy in range(-10, 11, 2):
            for dx in range(-10, 11, 2): v = place(A, B, cx * la + dx, cy * la + dy, *reg)[0]; best = max(best, (abs(v), v, t, dy, dx)[:4]) if abs(v) > best[0] else best
    return best[0]


def plain(a, b):
    """Both upright in the same frame: whole, and the bottom half of a."""
    A = S.feats(S.GREY[a], 110); out = collections.defaultdict(float); h, w = A["bright"].shape
    for s in np.arange(.9, 1.101, .02):
        B = S.feats(S.GREY[b], 110 * s)
        for dy in range(-11, 12):
            for dx in range(-11, 12):
                for k in S.KINDS:
                    for part, y0 in (("whole", 0), ("bottom", h // 2)):
                        v = place(A[k], B[k], w / 2 + dx, h / 2 + dy, y0, h, 0, w)[0]; v = abs(v) if k == "bright" else v; out[part, k] = max(out[part, k], v)
    return out


main = [("BROTHER", "LOCK-2022"), ("LOCK-2022", "BROTHER"), ("BROTHER", "LOCK"), ("LOCK", "BROTHER")]; kept = {}
print("\n=== known real pairs"); show("LOCK-2022", ctl, "known RELOCK"); show("known BRILL-2022", ctl, "BRINE-2")
print("\n=== the question"); 
for a, b in main: kept[a, b] = show(a, ctl, b)
print("\n=== finer detail, at each pair's best place")
for a, b in main:
    g, best = kept[a, b]; d = {n: detail(*((a, n) if (a, n) in R else (n, a)), g[n][best[n]]) for n in g}; o = sorted(d, key=d.get)[::-1]; print(f"{a} with {b}: {d[b]:.3f}, place {o.index(b) + 1} of {len(o)}; best {[(n, round(d[n], 3)) for n in o[:4]]}, middle {np.median(list(d.values())):.3f}")
print("\n=== plain overlay, both upright (not part of the mark)")
for a, b in main:
    d = {n: plain(a, n) for n in ctl + [b]}
    for k in (("whole", "bright"), ("whole", "edge"), ("bottom", "bright"), ("bottom", "edge")): o = sorted(d, key=lambda n: -d[n][k]); print(f"{a} with {b}, {k[0]} {k[1]}: {d[b][k]:.3f}, place {o.index(b) + 1} of {len(o)}; best {[(n, round(d[n][k], 3)) for n in o[:3]]}")
