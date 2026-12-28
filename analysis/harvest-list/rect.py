"""Test 1 of CHECKS.txt: a rectangle. PYTHON -B analysis/harvest-list/rect.py WORK planted|harvest [part of 2]"""
import sys, time; sys.path.insert(0, "analysis/harvest-list")
import numpy as np, numba as nb, core as C
NS = np.arange(983, 1401); LOW = (C.PY, C.PZ, C.PR, C.WR)
q = np.array(C.R[0, 133]); UPP = (C.PY, C.PZ, q[C.PY, C.PZ].astype(np.int64) - C.HALF, np.stack([np.array(C.R[1:, k]) for k in (132, 131, 130, 129)], 1).astype(np.int64)); UPP[3][UPP[3] >= 49548289] = -1; UPP[3][:] = np.where(UPP[3] >= C.HALF, UPP[3] - C.HALF, -1)
MOVES = np.array([(1, 0, 0, 0, 0), (0, 1, 0, 0, 0), (0, 0, 1, 0, 0), (0, 0, 0, 1, 0), (0, 0, 0, 0, 1), (1, 1, 0, 0, 0), (0, 0, 1, 1, 0), (1, 0, -1, 0, 0), (1, 0, 0, 1, 0), (0, 1, 1, 0, 0), (0, 1, 0, -1, 0), (1, 0, 0, 0, 1), (0, 1, 0, 0, -1), (0, 0, 1, 0, 1), (0, 0, 0, 1, -1), (2, 0, 0, 0, 0), (0, 2, 0, 0, 0), (0, 0, 2, 0, 0), (0, 0, 0, 2, 0)]); MOVES = np.r_[MOVES, -MOVES]
@nb.njit(cache=True)
def tables(m, PY, PZ, PR, WR):
    "for each anchor: squares of the plane before it in every corner rectangle; sides before it along every line"
    K = len(m); T = np.zeros((K, 258, 258), np.int32); V = np.zeros((K, 2, 5, 258, 258), np.int16)
    for i in range(K):
        for j in range(m[i]): T[i, PY[j] + 1, PZ[j] + 1] = 1
        for a in range(1, 258):
            s = 0
            for b in range(1, 258): s += T[i, a, b]; T[i, a, b] = T[i, a - 1, b] + s
        lim = PR[m[i]]
        for t in range(1, 5):
            k = 4 - t
            for x in range(256):
                s = 0; u = 0
                for c in range(256):
                    r = WR[0, k, x, c]; s += 0 <= r < min(lim, 24774144); V[i, 0, t, x, c + 1] = V[i, 0, t - 1, x, c + 1] + s
                    r = WR[1, k, c, x]; u += 0 <= r < min(lim, 24774144); V[i, 1, t, x, c + 1] = V[i, 1, t - 1, x, c + 1] + u
    return T, V
@nb.njit(cache=True)
def coarse(T, V, row, off, lo, hi, NS, h, step):
    K = len(row); best = np.full(len(NS), 1e18); arg = np.zeros((len(NS), 5), np.int64); y = np.empty(K); keep = np.empty(K, np.bool_); r3 = np.empty(K)
    for x0 in range(lo[0] - h, lo[0] + h + 1, step):
     for x1 in range(hi[0] - h, hi[0] + h + 1, step):
      for z0 in range(lo[1] - h, lo[1] + h + 1, step):
       for z1 in range(hi[1] - h, hi[1] + h + 1, step):
        if x0 < 2 or z0 < 2 or x1 > 254 or z1 > 254: continue
        for t in range(5):
            for i in range(K):
                y[i] = T[i, x1 + 1, z1 + 1] - T[i, x0, z1 + 1] - T[i, x1 + 1, z0] + T[i, x0, z0] - off[i]
                if t: y[i] += V[i, 0, t, x0 - 1, z1 + 1] - V[i, 0, t, x0 - 1, z0] + V[i, 0, t, x1, z1 + 1] - V[i, 0, t, x1, z0] + V[i, 1, t, z0 - 1, x1 + 1] - V[i, 1, t, z0 - 1, x0] + V[i, 1, t, z1, x1 + 1] - V[i, 1, t, z1, x0]
            keep[:] = True
            for it in range(3):
                n = 0; sr = 0.; sy = 0.
                for i in range(K):
                    if keep[i]: n += 1; sr += row[i]; sy += y[i]
                sr /= n; sy /= n; a = 0.; b = 0.
                for i in range(K):
                    if keep[i]: a += (row[i] - sr) ** 2; b += (row[i] - sr) * (y[i] - sy)
                b /= a; e = 0.
                for i in range(K): r3[i] = abs(y[i] - sy - b * (row[i] - sr))
                w = max(25., 3 * np.median(r3))
                for i in range(K): keep[i] = r3[i] < w
            for i in range(K): e += min(r3[i], 60.) ** 2
            for j in range(len(NS)):
                v = e + a * (NS[j] - b) ** 2
                if v < best[j]: best[j] = v; arg[j] = np.array([x0, x1, z0, z1, t])
    return best, arg
@nb.njit(cache=True)
def before(T, V, off, b, y):
    "squares of the list before every piece, for borders b[0:4] and sides b[4]"
    x0, x1, z0, z1, t = b[0], b[1], b[2], b[3], b[4]
    for i in range(len(off)):
        y[i] = T[i, x1 + 1, z1 + 1] - T[i, x0, z1 + 1] - T[i, x1 + 1, z0] + T[i, x0, z0] - off[i]
        if t: y[i] += V[i, 0, t, x0 - 1, z1 + 1] - V[i, 0, t, x0 - 1, z0] + V[i, 0, t, x1, z1 + 1] - V[i, 0, t, x1, z0] + V[i, 1, t, z0 - 1, x1 + 1] - V[i, 1, t, z0 - 1, x0] + V[i, 1, t, z1, x1 + 1] - V[i, 1, t, z1, x0]
@nb.njit(cache=True)
def sharp(T, V, row, off, lo, hi, n0, nn, lag, MOVES):
    """borders by counting: most pieces are placed to the square, so with the right borders they lie exactly on a line. Grid of 2 boxes from 26 boxes outside the reach of the rows to 4 inside, then single boxes for every n.
    Measure: mean distance from the line, at most 300 on the grid and 30 at the end"""
    K = len(row); best = np.full((nn, 5), 1e18); arg = np.zeros((nn, 5, 6), np.int64); y = np.empty(K); d = np.empty(K - lag); b = np.zeros(5, np.int64)
    for x0 in range(max(2, lo[0] - 26), lo[0] + 5, 2):
     for x1 in range(hi[0] - 4, min(254, hi[0] + 26) + 1, 2):
      for z0 in range(max(2, lo[1] - 26), lo[1] + 5, 2):
       for z1 in range(hi[1] - 4, min(254, hi[1] + 26) + 1, 2):
        for t in range(5):
            b[:] = np.array([x0, x1, z0, z1, t]); before(T, V, off, b, y)
            for i in range(K - lag): d[i] = (y[i + lag] - y[i]) / (row[i + lag] - row[i])
            m = int(np.round(np.median(d)))
            for n in range(max(m - 1, n0), min(m + 2, n0 + nn)):
                w = y - n * row; s = np.median(w); e = np.minimum(np.abs(w - s), 300.).sum()
                if e < best[n - n0, t]: best[n - n0, t] = e; arg[n - n0, t, :5] = b; arg[n - n0, t, 5] = int(np.round(s))
    end = np.full(nn, 1e18); out = np.zeros((nn, 6), np.int64)
    for turn in range(2):                                             # first from the best of the grid at every height of the sides, then from the borders of the neighboring n
        old = out.copy(); had = end.copy()
        for j in range(nn):
            for t in range(5):
                if turn == 0:
                    if best[j, t] > 1e17: continue
                    b = arg[j, t, :5].copy()
                else:
                    q = j + (-2, -1, 1, 2, 0)[t]
                    if t == 4 or q < 0 or q >= nn or had[q] > 1e17: continue
                    b = old[q, :5].copy()
                n = n0 + j; e = 0.; s = 0.
                for cap in (300., 30.):
                    before(T, V, off, b, y); w = y - n * row; s = np.median(w); e = np.minimum(np.abs(w - s), cap).sum()
                    for _ in range(40):
                        go = False
                        for m in MOVES:
                            c = b + m
                            if c[0] < 2 or c[2] < 2 or c[1] > 254 or c[3] > 254 or c[4] < 0 or c[4] > 4: continue
                            before(T, V, off, c, y); w = y - n * row; u = np.median(w); v = np.minimum(np.abs(w - u), cap).sum()
                            if v < e - 1e-9: e = v; s = u; b = c; go = True
                        if not go: break
                if e < end[j]: end[j] = e; out[j, :5] = b; out[j, 5] = int(np.round(s))
    return end / K, out
@nb.njit(cache=True)
def loss(L, B, row, n, s0, w, cap):
    "best start within w of s0, and the mean squared distance (capped) of the rows"
    b = 1e18; k = 0; N = len(L)
    for s in range(s0 - w, s0 + w + 1):
        if s + row[0] * n < 0: continue                              # no list begins before its first square
        e = 0.
        for i in range(len(row)):
            q = s + row[i] * n + (row[i] + 5) // 6
            for j in range(B.shape[1]):
                p = min(max(q + j, 0), N - 1); d = (L[p, 0] - B[i, j, 0]) ** 2 + (L[p, 1] - B[i, j, 1]) ** 2; e += d if d < cap else cap
            if e >= b: break
        if e < b: b = e; k = s
    return b / (len(row) * B.shape[1]), k
@nb.njit(cache=True)
def refine(PY, PZ, PR, WR, B, row, n, b0, s0, MOVES, sweeps):
    b = b0.copy(); e, s = loss(build(PY, PZ, PR, WR, b[0], b[1], b[2], b[3], b[4]), B, row, n, s0, 60, 400.)
    for _ in range(sweeps):
        go = False
        for m in MOVES:
            c = b + m
            if c[0] < 2 or c[2] < 2 or c[1] > 254 or c[3] > 254 or c[4] < 0 or c[4] > 4: continue
            v, u = loss(build(PY, PZ, PR, WR, c[0], c[1], c[2], c[3], c[4]), B, row, n, s, 12, 400.)
            if v < e - 1e-9: e = v; s = u; b = c; go = True
        if not go: break
    return b, s, e
build = C.build
def miss(L, p, a, rows, n, s, g):
    "mean squared miss per channel, pixel by pixel, in levels"
    j = np.arange(690) // 6; e = []
    for i, r in enumerate(rows): q = (s + r * n + C.first(r) + j).clip(0, len(L) - 1); e.append(((p[i, a[i]:a[i] + 690, :2] - (L[q] * g[2] / 256 + np.array(g[:2]))) ** 2).mean())
    return float(np.mean(e))
def fit(p, rows, hidden, base, half, g=None):
    """p: 70 x 700 x 3; rows, hidden: row numbers counted from row 630; base: first row of the sheet"""
    Q, a = C.squares(p); g0 = g or C.cube(Q[rows])[0]; row = np.array(rows); hid = np.array(hidden)
    for turn in range(2):
        B = np.ascontiguousarray(C.boxes(Q[row], g0)).astype(np.float32); m = []; rr = []; off = []
        for i, r in enumerate(row):
            for k in (0, 29, 58, 86): m.append(C.place(C.FULL, B[i, k:k + 29], 36.)[0]); rr.append(r); off.append(k + C.first(r))
        T, V = tables(np.array(m), *half); lo = np.floor(np.quantile(B.reshape(-1, 2), .004, axis=0)).astype(int); hi = np.ceil(np.quantile(B.reshape(-1, 2), .996, axis=0)).astype(int)
        e, arg = coarse(T, V, np.array(rr, float), np.array(off, float), lo, hi, NS, 8, 2); e2, arg2 = sharp(T, V, np.array(rr, float), np.array(off, float), lo, hi, NS[0], len(NS), 4 * (len(row) // 2), MOVES); del T, V
        def start(b, n): L = build(*half, *b); return min((loss(L, B, row, n, s, 0, 400.)[0], s) for s in range(-20, 700, 1))[1] if base == 0 else min((loss(L, B, row, n, s, 0, 400.)[0], s) for s in range(-base * n - 50, -base * n + len(L) // 2, 2))[1]
        o = np.argsort(e2); full = set(o[:25].tolist()) if turn else set(o[:12].tolist()); out = {}
        for j in (range(len(NS)) if turn else full): n = int(NS[j]); w = [refine(*half, B, row, n, arg[j], start(arg[j], n), MOVES, 30 if j in full else 2)] + ([refine(*half, B, row, n, arg2[j, :5], int(arg2[j, 5]), MOVES, 30)] if e2[j] < 1e9 else []); out[n] = min(w, key=lambda v: v[2])
        n = min(out, key=lambda n: out[n][2])
        for d in (-3, -2, -1, 1, 2, 3):                               # neighbors of the best one begin at its borders
            if n + d in out or not turn:
                v = refine(*half, B, row, n + d, out[n][0], out[n][1] - d * int(row.mean()), MOVES, 30)
                if n + d not in out or v[2] < out[n + d][2]: out[n + d] = v
        n = min(out, key=lambda n: out[n][2])
        if turn == 0:                                                 # origin and side again from the best list
            L = build(*half, *out[n][0]); q = np.concatenate([np.arange(115) + out[n][1] + r * n + C.first(r) for r in row]).clip(0, len(L) - 1); x = L[q] / 256; y = Q[row].reshape(-1, 2); w = ((x * g0[2] + np.array(g0[:2]) - y) ** 2).sum(1) < 25
            A = np.c_[np.r_[x[w, 0], x[w, 1]], np.r_[np.ones(w.sum()), np.zeros(w.sum())], np.r_[np.zeros(w.sum()), np.ones(w.sum())]]; v = np.linalg.lstsq(A, np.r_[y[w, 0], y[w, 1]], rcond=None)[0]
            if abs(v[0] - g0[2]) < 4: g0 = [v[1], v[2], v[0]]
    h = {k: miss(build(*half, *v[0]), p[hid], a[hid], hid, k, v[1], g0) for k, v in out.items()}; f = {k: miss(build(*half, *v[0]), p[row], a[row], row, k, v[1], g0) for k, v in out.items()}
    return n, out, f, h, g0
def line(tag, v): n, out, f, h, g = v; o = sorted((x, k) for k, x in h.items() if k != n); return "%s best n %d, fitted miss %.2f, hidden miss %.2f; next n by hidden miss %d at %.2f; borders %s sides %d start %d; cube %.2f %.2f %.2f" % (tag, n, f[n], h[n], o[0][1], o[0][0], out[n][0][:4].tolist(), out[n][0][4], out[n][1], *g)
if __name__ == "__main__":
    ev, od = list(range(0, 45, 2)), list(range(1, 45, 2)); ue, uo = list(range(46, 70, 2)), list(range(47, 70, 2))
    if sys.argv[2] == "harvest": from squares import pixels; J = [("HARVEST", "", 0, pixels()[629:699].astype(np.float32))]
    else: z = np.load(C.W + "/planted%s.npz" % sys.argv[3]); J = [(i[0], i[1], int(i[2]), z["x" + i[0]].astype(np.float32)) for i in z["info"]]
    for i, kind, n, p in J:
        t = time.time(); A = fit(p, ev, od, 0, LOW); B = fit(p, od, ev, 0, LOW); print(i, kind, "true n", n, "|", line("even rows:", A), "|", line("odd rows:", B), "| %.0f s" % (time.time() - t), flush=True)
        if kind == "":
            for nm, X in (("even", A), ("odd", B)): print(nm, "hidden miss by n, best 12:", sorted((round(x, 2), k) for k, x in X[3].items())[:12])
            for a, b in ((ue, uo), (uo, ue)): print(line("upper sheet:", fit(p, a, b, 46, UPP)), flush=True)
