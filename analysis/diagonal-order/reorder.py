"""OUR OWN lists: the decimated body in orders made for graphics cards and in walks, and a body in rings.   WORK=... reorder.py"""
import numpy as np, heapq; from data import *
def index(T): q, i = np.unique(np.round(T.reshape(-1, 3), 3), axis=0, return_inverse=True); return i.reshape(-1, 3)
def users(F): u = [[] for _ in range(F.max() + 1)]; [u[v].append(t) for t, f in enumerate(F) for v in f]; return u
def forsyth(F, size=32):
    U = users(F); live = [len(u) for u in U]; pos = [-1] * len(U); done = np.zeros(len(F), bool); cache = []; out = []
    def sc(v):
        if live[v] == 0: return -1.
        p = pos[v]; s = 0. if p < 0 else .75 if p < 3 else (1 - (p - 3) / (size - 3)) ** 1.5; return s + 2 * live[v] ** -.5
    S = [sc(v) for v in range(len(U))]; TS = [sum(S[v] for v in f) for f in F]; h = [(-s, t) for t, s in enumerate(TS)]; heapq.heapify(h); best = None
    while len(out) < len(F):
        if best is None:
            while True:
                s, t = heapq.heappop(h)
                if not done[t] and abs(-s - TS[t]) < 1e-9: best = t; break
        t = best; done[t] = True; out.append(t); f = list(F[t])
        for v in f: live[v] -= 1; U[v].remove(t)
        new = f + [v for v in cache if v not in f]
        for p, v in enumerate(new): pos[v] = p if p < size else -1
        touched = set()
        for v in new: S[v] = sc(v); touched.update(U[v])
        cache = new[:size]; best = None; b = -1
        for q in touched:
            TS[q] = sum(S[v] for v in F[q]); heapq.heappush(h, (-TS[q], q))
        for v in cache:
            for q in U[v]:
                if TS[q] > b: b = TS[q]; best = q
    return out
def tipsify(F, k=16):
    U = users(F); live = np.array([len(u) for u in U]); stamp = np.zeros(len(U), int); done = np.zeros(len(F), bool); dead = []; out = []; s = k + 1; cur = 0; f = 0
    while f >= 0:
        cand = []
        for t in U[f]:
            if done[t]: continue
            for v in F[t]:
                dead.append(v); cand.append(v); live[v] -= 1
                if s - stamp[v] > k: stamp[v] = s; s += 1
            out.append(t); done[t] = True
        n, m = -1, -1
        for v in cand:
            if live[v] > 0:
                p = s - stamp[v] if s - stamp[v] + 2 * live[v] <= k else 0
                if p > m: m, n = p, v
        if n < 0:
            while dead:
                d = dead.pop()
                if live[d] > 0: n = d; break
            while n < 0 and cur < len(U):
                if live[cur] > 0: n = cur
                cur += 1
        f = n
    return out
def sides(F):
    e = {}; [e.setdefault(tuple(sorted((f[i], f[(i + 1) % 3]))), []).append(t) for t, f in enumerate(F) for i in range(3)]; N = [[] for _ in F]
    for t, f in enumerate(F):
        for i in range(3): N[t] += [q for q in e[tuple(sorted((f[i], f[(i + 1) % 3])))] if q != t]
    return N
def walk(F, first):
    N = sides(F); seen = np.zeros(len(F), bool); out = []
    for a in range(len(F)):
        if seen[a]: continue
        st = [a]; seen[a] = True; i = 0
        while i < len(st) if first else st:
            t = st[i] if first else st.pop(); i += 1; out.append(t)
            for q in N[t]:
                if not seen[q]: seen[q] = True; st.append(q)
    return out
def strips(F):
    """greedy strips: from a free triangle with fewest free neighbours nearby, leave by the sides in turn as a strip does; the strips one behind another"""
    N = sides(F); done = np.zeros(len(F), bool); out = []; nxt = 0
    while len(out) < len(F):
        c = [q for t in out[-40:] for q in N[t] if not done[q]]
        if c: t = min(c, key=lambda q: sum(not done[x] for x in N[q]))
        else:
            while done[nxt]: nxt += 1
            t = nxt
        last = None; prev = None
        while True:
            done[t] = True; out.append(t); go = [q for q in N[t] if not done[q]]
            if not go: break
            if prev is not None:                                     # a strip never turns twice about the same corner if it can be helped
                piv = set(F[t]) & set(F[prev]); g2 = [q for q in go if len(piv & set(F[q])) == 1 and (last is None or not (piv & set(F[q])) <= {last})]; go = g2 or go
                last = next(iter(piv & set(F[go[0]])), None)
            prev, t = t, go[0]
    return out
for suf in ("", "-b"):
    T = np.load(f"{W}/made-decimate{suf}.npy"); F = index(T)
    for k, f in (("cache", forsyth), ("tipsify", tipsify), ("strips", strips), ("spread", lambda F: walk(F, True)), ("walk", lambda F: walk(F, False))):
        o = np.array(f(F)); assert len(set(o)) == len(F) == len(o), k; np.save(f"{W}/made-{k}{suf}.npy", T[o]); d = L(np.diff(T[o].mean(1), axis=0)); print(k + suf, len(o), "middle step", np.median(d).round(2), "steps over 20 levels", (d > 20).sum())
    c, s = T.reshape(-1, 3).mean(0), T.reshape(-1, 3); w, v = np.linalg.eigh(np.cov(s.T)); a, b = 75, 98; th = np.linspace(0, np.pi, a + 1); ph = np.arange(b) * 2 * np.pi / b; rad = np.sqrt(3 * w[::-1]) ; bump = lambda t, p: 1 + .12 * np.sin(3 * t + 2 * np.sin(p) + (1 if suf else 0)) ; P = np.array([[np.array([np.cos(t), np.sin(t) * np.cos(p), np.sin(t) * np.sin(p)]) * rad * bump(t, p) for p in ph] for t in th]) @ v[:, ::-1].T + c; o = []
    for i in range(a):
        for j in range(b):
            A, B, C_, D_ = P[i, j], P[i + 1, j], P[i + 1, (j + 1) % b], P[i, (j + 1) % b]
            if i < a - 1: o.append((A, B, C_))
            if i > 0: o.append((A, C_, D_))
    np.save(f"{W}/made-rings2{suf}.npy", np.array(o)); print("rings2" + suf, len(o))
