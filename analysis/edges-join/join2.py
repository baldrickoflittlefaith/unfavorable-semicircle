"""Second version of join.py (CHECKS.txt): scale and depth chosen by the power on inside lines, slow shading taken off, borders set apart.
nice PY -B analysis/edges-join/join2.py FOLDER > analysis/edges-join/result2.txt   (also writes join2.tsv)"""
import sys, csv, numpy as np
from pathlib import Path; from scipy.stats import rankdata
sys.path.insert(0, str(Path(__file__).resolve().parent)); src = (Path(__file__).resolve().parent / "join.py").read_text().split("rows = []")[0]; exec(src)      # pairs, far, p_of, lists
def flat(A, M):
    q = max(3, A.shape[1] // 4) | 1; k = np.ones(q); s = lambda x: np.apply_along_axis(lambda v: np.convolve(v, k, "full")[q // 2:q // 2 + len(v)], 1, x); n = np.maximum(s(M), 1); return np.stack([(A[..., c] - s(A[..., c] * M) / n) * M for c in range(3)], 2)
def scale(z, m, how):
    if how == "log": return np.log1p(np.maximum(z, 0)).astype(float)
    if how == "plain": return np.maximum(z, 0).astype(float)
    o = np.zeros(z.shape); k = m > 0
    for c in range(3): o[..., c][k] = rankdata(z[..., c][k]) / k.sum()
    return o
def deep(C, d):
    "average likeness of lines a, a-1, .. with b, b+1, .. (a the last of one side, b the first of the other), pairs at most d apart"
    n, q = C.shape; S = np.zeros(C.shape); N = np.zeros(C.shape)
    for i in range(d):
        for j in range(d - i): x = np.full(C.shape, np.nan); x[i:, :q - j] = C[:n - i, j:]; k = np.isfinite(x); S[k] += x[k]; N[k] += 1
    with np.errstate(all="ignore"): return np.where(N * 2 >= d * (d + 1) / 2, S / N, np.nan)
def stats(C, d, L, lim):
    S = deep(C, d); n = len(S); i, j = far(n); f = S[j, i]; f = np.sort(f[np.isfinite(f)]); near = np.diagonal(S, 1).copy(); step = 1      # S[j, i]: j the last line, i the first one round the seam
    if np.isfinite(near).mean() < .5: near = np.diagonal(S, 2).copy(); step = 2
    if not len(f) or not np.isfinite(near).any(): return None
    fm, nm = np.median(f), np.nanmedian(near); p = np.array([p_of(f, x) if np.isfinite(x) else 1 for x in near]); hit = (p <= lim) & ((near - fm) / (nm - fm) >= .5); T = None
    if L is not None: T = deep(L, d); hit &= ~(np.diagonal(T, step) >= near)
    return S, f, near, fm, nm, hit, T, step
SET = [(h, d) for d in (1, 2, 4) for h in ("log", "plain", "rank")]; rows = []; J = lambda r, x: (x - r["far"]) / (r["near"] - r["far"])
KEY = [(n, s) for n in Z for s in ("lr", "tb") if (n, s) not in SKIP]; lim = .05 / sum(k not in CONTROL for k in KEY)
def lines(name, side, how):
    m = (Z[name][..., 0] >= 0).astype(float); a = scale(Z[name], m, how); A, M = (a, m) if side == "tb" else (a.transpose(1, 0, 2), m.T); return flat(A, M), M
for name, side in KEY:
    timed = side == "lr" and name not in STILL; best = None
    for how in ("log", "plain", "rank"):
        A, M = lines(name, side, how); C = pairs(A, M); L = pairs(A[:, :-1], M[:, :-1], A[:, 1:], M[:, 1:]) if timed else None
        for d in (1, 2, 4):
            if len(C) < 8 * d: continue
            t = stats(C, d, L, lim); o = SET.index((how, d))
            if t and (best is None or (t[5].mean(), -o) > best[0]): best = ((t[5].mean(), -o), how, d, t, C)
    if best is None: rows.append(dict(name=name, side=side, n=0, answer="EMPTY EDGE")); continue
    (pw, _), how, d, (S, f, near, fm, nm, hit, T, step), C = best; n = len(C); s = S[n - 1, 0]; A, M = lines(name, side, how); r = dict(name=name, side=side, n=n, length=A.shape[1], scale=how, depth=d, seam=s, near=nm, far=fm, pairs=len(f), power=pw, p=p_of(f, s) if np.isfinite(s) else np.nan, late=T[n - 1, 0] if timed else np.nan)
    r["join"] = J(r, s); e = np.nanmedian(np.diagonal(C, step)); g = np.nanmedian(C[far(n)]); r["edge"] = float(np.nanmin([(C[0, step] - g) / (e - g), (C[n - 1 - step, n - 1] - g) / (e - g)])) if np.isfinite([C[0, step], C[n - 1 - step, n - 1]]).all() else np.nan
    z = []; R = np.random.default_rng(1)
    if n < 1100:
        for _ in range(200 if n < 600 else 60):
            x = int(n * R.uniform(.4, .9)); x0 = R.integers(n - x + 1); q = A.shape[1]; y = int(q * R.uniform(.4, .9)); y0 = R.integers(q - y + 1); a, m = A[x0:x0 + x, y0:y0 + y], M[x0:x0 + x, y0:y0 + y]; t = stats(pairs(a, m), d, pairs(a[:, :-1], m[:, :-1], a[:, 1:], m[:, 1:]) if timed else None, lim)
            if not t or not np.isfinite(t[0][-1, 0]): continue
            v = t[0][-1, 0]; z.append(p_of(t[1], v) <= max(lim, 1 / (1 + len(t[1]))) and (v - t[3]) / (t[4] - t[3]) >= .5 and not (timed and t[6][-1, 0] >= v))
    r["false"] = np.mean(z) if z else np.nan; r["w"] = (sum(z), len(z)); parts = []
    for x in np.array_split(np.arange(A.shape[1]), 8):
        if len(x) < 10: parts.append(np.nan); continue
        c = lambda a, b: pairs(A[a:a + 1][:, x], M[a:a + 1][:, x], A[b:b + 1][:, x], M[b:b + 1][:, x])[0, 0]; q = lambda a, b: np.nanmean([c((a - i) % n, (b + j) % n) if a - i >= 0 and b + j < n else np.nan for i in range(d) for j in range(d - i)])
        with np.errstate(all="ignore"):
            import warnings; warnings.simplefilter("ignore"); ins = np.nanmedian([q(k, k + step) for k in range(d, n - d - step, max(1, n // 60))]); parts.append((q(n - 1, 0) - fm) / (ins - fm))
    r["parts"] = parts; rows.append(r); print(name, side, file=sys.stderr, flush=True)
T = [r for r in rows if (r["name"], r["side"]) not in CONTROL and np.isfinite(r.get("p", np.nan))]; m = len(T); o = sorted(T, key=lambda r: r["p"]); ok = True
for k, r in enumerate(o): ok = ok and r["p"] <= .05 / (m - k); r["holm"] = ok
b = max([k + 1 for k, r in enumerate(o) if r["p"] <= .05 * (k + 1) / m], default=0)
for k, r in enumerate(o): r["fdr"] = k < b
for r in rows:
    if "answer" in r: continue
    r.setdefault("holm", r["p"] <= lim); r.setdefault("fdr", r["p"] <= lim); late = r["late"] >= r["seam"]; good = r["join"] >= .5 and not late; pt = np.array(r["parts"]); whole = np.nansum(pt >= .25) >= 5
    a = "EMPTY EDGE" if not np.isfinite(r["seam"]) else "JOINS" if r["holm"] and good else "candidate" if (r["fdr"] and good) or (r["holm"] and .25 <= r["join"] < .5 and not late) else "row after row" if late and r["fdr"] else "does not join" if r["power"] >= .8 and (r["p"] > .05 or r["join"] < .25) else "undecided"
    if a in ("JOINS", "candidate"): a = "border" if not r["edge"] >= .25 else a + (" on the whole edge" if whole else " in parts") if a == "JOINS" else a
    r["answer"] = a
W = np.array([r["w"] for r in rows if "w" in r]).sum(0); print("%d pairs of edges judged; limit of Holm's first step %.2g; %d pass a false discovery rate of 5%%. FALSE over all pictures: %d of %d windows (%.2f%%). POWER of 80%% or more: %d" % (m, .05 / m, b, *W, 100 * W[0] / W[1], sum(r["power"] >= .8 for r in T)))
print("%-28s %-3s %5s %-5s %s | seam  near   far  JOIN      p  | next row | border | POWER FALSE | JOIN by eighths | answer" % ("picture", "", "lines", "scale", "d")); O = ["JOINS on", "JOINS in", "candidate", "border", "row", "undecided", "does", "EMPTY"]
for r in sorted(rows, key=lambda r: ((r["name"], r["side"]) in CONTROL, next(i for i, x in enumerate(O) if r["answer"].startswith(x)), r.get("p", 9))):
    if r["n"] == 0: print("%-28s %-3s EMPTY EDGE" % (r["name"], r["side"])); continue
    print("%-28s %-3s %5d %-5s %d | %5.2f %5.2f %5.2f %5.2f %.5f | %8s | %5.2f | %5.2f %5.2f | %s | %s%s%s" % (r["name"], r["side"], r["n"], r["scale"], r["depth"], r["seam"], r["near"], r["far"], r["join"], r["p"], "" if np.isnan(r["late"]) else "%.2f" % r["late"], r["edge"], r["power"], r["false"], " ".join("%5.1f" % x for x in r["parts"]), r["answer"], " (too few lines for the limit)" if 1 / (1 + r["pairs"]) > lim else "", " CONTROL, cannot join" if (r["name"], r["side"]) in CONTROL else ""))
with open(Path(__file__).resolve().parent / "join2.tsv", "w") as h:
    k = "name side n length scale depth seam near far join pairs p late edge power false holm fdr answer".split(); t = csv.writer(h, delimiter="\t"); t.writerow(k); t.writerows([[("%.5g" % r[x] if isinstance(r.get(x), float) else r.get(x, "")) for x in k] for r in rows])
