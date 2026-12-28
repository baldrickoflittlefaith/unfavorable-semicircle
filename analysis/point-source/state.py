"""E2, E4, E5: the full / empty state of the 33^3 grid corners that gives POINT's parent faces, in order.   nice PYTHON -B analysis/point-source/state.py WORK > analysis/point-source/state.txt
Start: a cut of least cost through the faces placed one by one (surface.py). Then single corners are turned over wherever that lowers the cost of laying the state's faces, in rank order, on POINT's groups:
matched = (distance / 0.3 box)^2 / 8, + 6 if it looks the wrong way; a face without a group or a group without a face = 6 (0.5 for a face next to an absent clip's group)."""
import sys, numpy as np, numba as nb; sys.path.insert(0, "analysis/remesh-order"); import rule; from scipy.sparse import csr_matrix; from scipy.sparse.csgraph import maximum_flow, breadth_first_order
n = 32; T = rule.rule("remesh", 5); m = n + 1; RT = np.full(T.max() + 1, -1); ix = np.argwhere(T >= 0); BY = np.zeros((T.max() + 1, 4), np.int64); BY[T[tuple(ix.T)]] = ix
@nb.njit(cache=True)
def faces(s, BY):
    o = np.empty((len(BY), 5), np.int64); c = 0
    for r in range(len(BY)):
        d, x, y, z = BY[r]; a = s[x, y, z]; b = s[x + (d == 0), y + (d == 1), z + (d == 2)]
        if a != b: o[c, :4] = BY[r]; o[c, 4] = 1 if a else -1; c += 1
    return o[:c]
@nb.njit(cache=True)
def lay(F, mid, nor, full, W, back):
    nF, nP = len(F), len(mid); prev = np.full(nP + 1, 1e18); cur = prev.copy()
    prev[0] = 0.
    for j in range(1, nP + 1): prev[j] = prev[j - 1] + (6. if full[j - 1] else .5)
    for i in range(1, nF + 1):
        ce = int(i * nP / nF); lo, hi = max(0, ce - W), min(nP, ce + W); cur[:] = 1e18; d = F[i - 1, 0]
        for j in range(lo, hi + 1):
            b = prev[j] + (0. if j >= nP and nF - i < 40 else 6.); w = 1
            if j > 0:
                u = cur[j - 1] + (6. if full[j - 1] else .5)
                if u < b: b = u; w = 2
                if full[j - 1]:
                    q = 0.
                    for a in range(3): q += (mid[j - 1, a] - F[i - 1, 1 + a] - (.5 if a == d else 0.)) ** 2
                    u = prev[j - 1] + min(q / .72 + (6. if nor[j - 1, d] * F[i - 1, 4] < -.1 else 0.), 30.)
                else: u = prev[j - 1] + .1
                if u < b: b = u; w = 3
            cur[j] = b
            if len(back) > 1: back[i, j] = w
        prev, cur = cur, prev
    return prev[nP]
@nb.njit(cache=True)
def improve(s, mid, nor, full, BY, cand, it, seed, temp):
    np.random.seed(seed); nob = np.zeros((1, 1), np.int8); v = lay(faces(s, BY), mid, nor, full, 60, nob); best = v; bs = s.copy()
    for k in range(it):
        t = temp * (1 - k / it) + 1e-3; q = cand[np.random.randint(len(cand))]; two = np.random.random() < .3; q2 = q.copy()
        if two: a = np.random.randint(3); q2[a] += 1 if np.random.random() < .5 else -1; two = q2.min() >= 1 and q2.max() < 32
        s[q[0], q[1], q[2]] ^= 1
        if two: s[q2[0], q2[1], q2[2]] ^= 1
        u = lay(faces(s, BY), mid, nor, full, 60, nob)
        if u < v or np.random.random() < np.exp((v - u) / t): v = u
        else:
            s[q[0], q[1], q[2]] ^= 1
            if two: s[q2[0], q2[1], q2[2]] ^= 1
        if v < best - 1e-9: best = v; bs = s.copy()
    return bs, best
def match(s, mid, nor, full):
    F = faces(s, BY); back = np.zeros((len(F) + 1, len(mid) + 1), np.int8); v = lay(F, mid, nor, full, 60, back); i, j = len(F), len(mid); M = np.full(len(F), -1)
    while i > 0 or j > 0:
        w = back[i, j] if i > 0 else 2
        if w == 1: i -= 1
        elif w == 2: j -= 1
        else: i -= 1; j -= 1; M[i] = j
    return F, M, v
def cut(e, sg, sm=.6):
    k = e[:, 0] >= 0; e, sg = e[k], sg[k]; un = np.zeros((m,) * 3); a = e[:, 1:]; b = a + np.eye(3, dtype=int)[e[:, 0]]; np.add.at(un, tuple(a.T), sg); np.add.at(un, tuple(b.T), -sg); un[[0, -1]] = un[:, [0, -1]] = un[:, :, [0, -1]] = -50; have = np.zeros((3, m, m, m), bool); have[tuple(e.T)] = True
    I = np.arange(m ** 3).reshape((m,) * 3); s_, t_ = m ** 3, m ** 3 + 1; r, c, w = [], [], []; K = 100
    for d in range(3): A = [slice(None)] * 3; B = list(A); A[d] = slice(0, -1); B[d] = slice(1, None); h = ~have[d][tuple(A)]; x, y = I[tuple(A)][h], I[tuple(B)][h]; r += [x, y]; c += [y, x]; w += [np.full(len(x), int(sm * K))] * 2
    u = un.ravel(); p = u > 0; r += [np.full(p.sum(), s_), I.ravel()[u < 0]]; c += [I.ravel()[p], np.full((u < 0).sum(), t_)]; w += [(u[p] * K).astype(int), (-u[u < 0] * K).astype(int)]
    G = csr_matrix((np.concatenate(w).astype(np.int32), (np.concatenate(r), np.concatenate(c))), shape=(m ** 3 + 2,) * 2); f = maximum_flow(G, s_, t_).flow; res = G - f; res.data[res.data < 0] = 0; res.eliminate_zeros(); o = breadth_first_order(res, s_, return_predecessors=False); s = np.zeros(m ** 3 + 2, np.uint8); s[o] = 1; return s[:-2].reshape((m,) * 3)
def fit(mid, nor, full, e, sg, runs=3, it=25000):
    s = cut(e, sg); F, M, v = match(s, mid, nor, full); print("   after the cut: full", s.sum(), "faces", len(F), "cost", round(v, 1), flush=True); best = None
    for k in range(runs):
        F, M, v = match(s, mid, nor, full); badF = F[M < 0]; free = np.setdiff1d(np.flatnonzero(full), M[M >= 0]); near = [x for x in badF[:, 1:4]] + [np.round(mid[i]).astype(int) for i in free]; g = np.zeros((m,) * 3, bool); 
        d2 = np.zeros(len(F)); q = M >= 0; q[q] = full[M[q]]; d2[q] = ((mid[M[q]] - F[q, 1:4] - .5 * np.eye(3)[F[q, 0]]) ** 2).sum(1); near += [x for x in F[d2 > .5][:, 1:4]]
        for x in near: a = np.maximum(np.array(x) - 1, 1); b = np.minimum(np.array(x) + 3, n); g[a[0]:b[0], a[1]:b[1], a[2]:b[2]] = True
        c = np.argwhere(g)
        if not len(c): break
        s, v = improve(s, mid, nor, full, BY, c, it, k, (1., .3, .01)[k]); F, M, _ = match(s, mid, nor, full); print(f"   round {k}: {len(c)} corners tried, cost {v:.1f}, full {s.sum()}, faces {len(F)}, without a group {(M < 0).sum()}, groups without a face {full.sum() - np.isin(np.flatnonzero(full), M).sum()}", flush=True)
    return s
if __name__ == "__main__":
    S = sys.argv[1]; z = np.load(S + "/surf.npz"); full = np.isfinite(np.load(S + "/Q.npy")).reshape(-1, 16, 12).all((1, 2)); s = fit(z["mid"], z["nor"], full, z["e"], z["sg"]); np.save(S + "/state.npy", s); F, M, v = match(s, z["mid"], z["nor"], full)
    k = M >= 0; w = np.zeros(len(F), bool); w[k] = full[M[k]]; d = z["mid"][M[w]] - F[w, 1:4] - .5 * np.eye(3)[F[w, 0]]; print("POINT: faces", len(F), "matched", w.sum(), "looking the wrong way", (z["nor"][M[w], F[w, 0]] * F[w, 4] < 0).sum(), "distance over 0.75 box", (np.linalg.norm(d, axis=1) > .75).sum(), "; faces without a group: numbers", np.flatnonzero(M < 0).tolist()); a = np.argwhere(s); print("extent of the full corners", a.min(0), a.max(0), "full", len(a))
