"""Do opposite edges join?   nice PY -B analysis/edges-join/join.py FOLDER > analysis/edges-join/result.txt   (FOLDER from pictures.py; also writes join.tsv)   Words and marks: CHECKS.txt"""
import sys, csv, numpy as np
from pathlib import Path
H = Path(__file__).resolve().parent; Z = np.load(sys.argv[1] + "/pictures.npz"); R = np.random.default_rng(1)
CONTROL = {("BRINE", "tb"), ("BRILL 49999", "tb"), ("NIL", "tb"), ("DEPTH", "tb")}      # strips of larger pictures: cannot join
SKIP = {("BRINE", "lr"), ("BRILL 49999", "lr"), ("NIL", "lr"), ("DEPTH", "lr"), ("FORM", "tb"), ("COEF", "tb")}      # second copies; pictures cut short
STILL = {"REDLOC", "DELOCK opening", "SQEN", "RESQEN"}
def pairs(A, M, B=None, N=None):
    "likeness of every line of A with every line of B (lines x places x 3), over places known in both"
    if B is None: B, N = A, M
    n = M @ N.T; num = 0; va = 0; vb = 0
    for c in range(3):
        a, b = A[..., c] * M, B[..., c] * N; s, t = a @ N.T, M @ b.T; k = np.maximum(n, 1); num = num + a @ b.T - s * t / k; va = va + (a * a) @ N.T - s * s / k; vb = vb + M @ (b * b).T - t * t / k
    with np.errstate(all="ignore"): out = num / np.sqrt(va * vb)
    out[(n < 15) | (va < 1e-3 * n) | (vb < 1e-3 * n)] = np.nan; return out
def far(n): i, j = np.triu_indices(n, 1); d = j - i; k = (d >= n / 4) & (d <= n - n / 4); return i[k], j[k]
def judge(C):
    n = len(C); near = np.array([C[i, i + 1] for i in range(n - 1)]); step = 1
    if np.isfinite(near).mean() < .5: near = np.array([C[i, i + 2] for i in range(n - 2)]); step = 2
    f = C[far(n)]; f = np.sort(f[np.isfinite(f)]); return near, step, f, np.median(f), np.nanmedian(near)
p_of = lambda f, x: (1 + len(f) - np.searchsorted(f, x - 1e-12)) / (1 + len(f))
rows = []
for name in Z:
    a = np.log1p(np.maximum(Z[name], 0)).astype(float); m = (Z[name][..., 0] >= 0).astype(float); a = a - a.mean((0, 1))
    for side in ("lr", "tb"):
        if (name, side) in SKIP: continue
        A, M = (a, m) if side == "tb" else (a.transpose(1, 0, 2), m.T); C = pairs(A, M); n = len(C); near, step, f, fm, nm = judge(C); s = C[n - 1, 0]
        v = np.array([sum(A[i, M[i] > 0, c].var() for c in range(3)) if M[i].sum() > 5 else np.nan for i in range(n)]) ** .5; empty = min(v[0], v[-1]) < .1 * np.nanmedian(v); late = -9.; L = None
        if side == "lr" and name not in STILL: L = pairs(A[:, :-1], M[:, :-1], A[:, 1:], M[:, 1:]); late = L[n - 1, 0]       # last of a row with first of the NEXT row
        w = []
        for _ in range(200):
            x = int(n * R.uniform(.4, .9)); x0 = R.integers(n - x + 1); q = A.shape[1]; y = int(q * R.uniform(.4, .9)); y0 = R.integers(q - y + 1); w.append((x0, x, y0, y))
        rows.append(dict(name=name, side=side, n=n, length=A.shape[1], seam=s, near=nm, far=fm, join=(s - fm) / (nm - fm), pairs=len(f), p=p_of(f, s) if np.isfinite(s) else np.nan, late=late, empty=bool(empty), step=step, w=w, f=f, C=C if n < 1100 else None, L=L if n < 1100 else None, nr=near, A=A.astype(np.float32), M=M.astype(np.float32)))
T = [r for r in rows if (r["name"], r["side"]) not in CONTROL and not r["empty"] and np.isfinite(r["p"])]; m = len(T); lim = .05 / m
o = sorted(T, key=lambda r: r["p"]); ok = True
for k, r in enumerate(o): ok = ok and r["p"] <= .05 / (m - k); r["holm"] = ok
b = max([k + 1 for k, r in enumerate(o) if r["p"] <= .05 * (k + 1) / m], default=0)
for k, r in enumerate(o): r["fdr"] = k < b
F = [0, 0]
for r in rows:
    n, f = r["n"], r["f"]; nr = r["nr"]; r.setdefault("holm", r["p"] <= lim); r.setdefault("fdr", r["p"] <= lim); q = np.array([p_of(f, x) if np.isfinite(x) else 1 for x in nr]); j = (nr - r["far"]) / (r["near"] - r["far"]); hit = (q <= lim) & (j >= .5)
    if r["L"] is not None: hit &= np.array([not r["L"][i, i + r["step"]] >= nr[i] for i in range(len(nr))])
    r["power"] = hit.mean(); r["floor"] = 1 / (1 + len(f)) > lim; z = []
    if n < 1100:
        for x0, x, y0, y in r["w"][: 200 if n < 600 else 60]:
            A, M = r["A"][x0:x0 + x, y0:y0 + y], r["M"][x0:x0 + x, y0:y0 + y]; C = pairs(A, M); nn, _, g, gm, gn = judge(C); s = C[-1, 0]
            if not np.isfinite(s) or not len(g): continue
            hit = p_of(g, s) <= max(lim, 1 / (1 + len(g))) and (s - gm) / (gn - gm) >= .5       # where the window has too few pairs, being the best of all counts
            if hit and r["L"] is not None: hit = pairs(A[-1:, :-1], M[-1:, :-1], A[:1, 1:], M[:1, 1:])[0, 0] < s
            z.append(hit)
    r["false"] = np.mean(z) if z else np.nan; F[0] += sum(z); F[1] += len(z)
    late = r["late"] >= r["seam"]; good = r["join"] >= .5 and not late
    r["answer"] = "EMPTY EDGE" if r["empty"] or not np.isfinite(r["seam"]) else "JOINS" if r["holm"] and good else "candidate" if (r["fdr"] and good) or (r["holm"] and .25 <= r["join"] < .5 and not late) else "row after row" if late and r["fdr"] else "does not join" if r["power"] >= .8 and (r["p"] > .05 or r["join"] < .25) else "undecided"
print("%d pairs of edges judged, limit of Holm's first step %.2g; %d pass a false discovery rate of 5%%. FALSE over all pictures: %d of %d windows (%.2f%%)" % (m, lim, b, *F, 100 * F[0] / F[1]))
print("%-32s %-3s %5s | seam  near   far  JOIN      p  | next row | POWER FALSE | answer" % ("picture", "", "lines"))
for r in sorted(rows, key=lambda r: ((r["name"], r["side"]) in CONTROL, ["JOINS", "candidate", "row after row", "undecided", "does not join", "EMPTY EDGE"].index(r["answer"]), r["p"])):
    print("%-32s %-3s %5d | %5.2f %5.2f %5.2f %5.2f %.5f | %8s | %5.2f %5.2f | %s%s%s" % (r["name"], r["side"], r["n"], r["seam"], r["near"], r["far"], r["join"], r["p"], "" if r["late"] == -9 else "%.2f" % r["late"], r["power"], r["false"], r["answer"], " (too few lines for the limit)" if r["floor"] else "", " CONTROL, cannot join" if (r["name"], r["side"]) in CONTROL else ""))
print("\nLIKENESS BY EIGHTHS OF THE EDGE: seam | middle of neighbors inside")
for r in rows:
    if r["answer"] in ("JOINS", "candidate"):
        e = np.array_split(np.arange(r["length"]), 8); c = lambda i, j, x: pairs(r["A"][i:i + 1, x], r["M"][i:i + 1, x], r["A"][j:j + 1, x], r["M"][j:j + 1, x])[0, 0]; n = r["n"]
        print("%-32s %-3s" % (r["name"], r["side"]), " ".join("%5.2f" % c(n - 1, 0, x) for x in e), "|", " ".join("%5.2f" % np.nanmedian([c(i, i + r["step"], x) for i in range(0, n - r["step"], max(1, n // 100))]) for x in e))
with open(H / "join.tsv", "w") as h:
    k = "name side n length seam near far join pairs p late power false holm fdr answer".split(); t = csv.writer(h, delimiter="\t"); t.writerow(k); t.writerows([[("%.5g" % r[x] if isinstance(r[x], float) else r[x]) for x in k] for r in rows])
