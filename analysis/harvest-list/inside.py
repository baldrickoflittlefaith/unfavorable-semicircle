"""Tests 2 and 2b of CHECKS.txt: the step without an outline. PYTHON -B analysis/harvest-list/inside.py WORK planted|harvest"""
import sys; sys.path.insert(0, "analysis/harvest-list")
import numpy as np, core as C
NS = np.arange(983, 1401)
def hits(d, r): return np.array([(np.abs(d - n - (C.first(r + 1) - C.first(r))) <= 6).sum() for n in NS])
def judge(p):
    Q, a = C.squares(p); g, c, k = C.cube(Q[:45]); r = np.arange(44); d = np.diff(k); e = r % 2 == 0; he, ho, h = hits(d[e], r[e]), hits(d[~e], r[~e]), hits(d, r)
    n = NS[he == he.max()]; m = NS[ho == ho.max()]; ne = int(np.median(n)); no = int(np.median(m)); b = int(np.median(NS[h == h.max()])); far = h[np.abs(NS - b) > 12].max()
    ok = abs(ne - no) <= 6 and h.max() >= 17.6 and h.max() >= 2 * far
    return dict(n=b, even=ne, odd=no, hits=int(h.max()), far=int(far), ok=ok, g=g, cost=c, k=k, d=d)
def seams(p, g, rows=range(45)):
    "2b: exact gaps between the last piece of a row and the first of the next"
    Q, a = C.squares(p); B = C.boxes(Q, g); v = np.array([[C.place(C.FULL, B[r][k:k + 29], 36.)[0] - k - C.first(r) for k in (0, 29, 58, 86)] for r in rows]); d = v[1:, 0] - v[:-1, 3]; e = np.arange(len(d)) % 2 == 0
    f = lambda d: np.array([(np.abs(d - n) <= 1).sum() for n in NS]); he, ho, h = f(d[e]), f(d[~e]), f(d); mid = lambda h: int(np.median(NS[h == h.max()])); b = mid(h); far = int(h[np.abs(NS - b) > 2].max())
    return dict(n=b, even=mid(he), odd=mid(ho), hits=int(h.max()), far=far, ok=bool(abs(mid(he) - mid(ho)) <= 1 and h.max() >= 6 and h.max() >= 3 * far), d=d, v=v)
if __name__ == "__main__":
    if sys.argv[2] == "harvest": from squares import pixels; J = [("HARVEST", "", 0, pixels()[629:699].astype(np.float32))]
    else: J = [(i[0], i[1], int(i[2]), z["x" + i[0]].astype(np.float32)) for z in (np.load(C.W + "/planted%s.npz" % k) for k in "01") for i in z["info"]]
    for i, kind, n, p in J:
        v = judge(p); print(i, kind, "true n %d | best n %d, even pairs %d, odd pairs %d; hits %d of 44, best n elsewhere %d; mark %s%s | cube %.2f %.2f %.2f, miss %.2f" % (n, v["n"], v["even"], v["odd"], v["hits"], v["far"], "met" if v["ok"] else "missed", "" if kind == "" else ", right" if abs(v["n"] - n) <= 6 else ", wrong", *v["g"], v["cost"]), flush=True)
        w = seams(p, v["g"]); print("   2b: best n %d, even rows %d, odd rows %d; seams %d of 44, best n elsewhere %d; mark %s%s" % (w["n"], w["even"], w["odd"], w["hits"], w["far"], "met" if w["ok"] else "missed", "" if kind == "" else ", right" if abs(w["n"] - n) <= 1 else ", wrong"), flush=True)
        if kind == "": print("gaps:", w["d"].tolist()); print("place of every piece less its distance in the list for n = 0:", w["v"].tolist())
        if kind == "": print("places:", v["k"].tolist(), "\ndifferences:", v["d"].tolist())
