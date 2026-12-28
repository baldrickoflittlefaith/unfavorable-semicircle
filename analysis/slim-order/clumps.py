"""The clumps in SLIM 0 and SLIM 3 averaged: number, places, shares, form, order in time. Rules in CHECKS.txt, 3B.   nice PYTHON -B analysis/slim-order/clumps.py > analysis/slim-order/clumps.txt"""
import numpy as np, torch; from scipy.stats import chi2_contingency; from periods import slim, dev
np.set_printoptions(precision=2, suppress=True, linewidth=200)
def dens(q, x, h):
    out = []
    for c in torch.split(q, 2000): out.append(torch.exp(-torch.cdist(c, x) ** 2 / (2 * h * h)).sum(1))
    return torch.cat(out) / len(x)
def climb(x, h, steps=400):
    q = x.clone()
    for _ in range(steps):
        r = []
        for c in torch.split(q, 2000): w = torch.exp(-torch.cdist(c, x) ** 2 / (2 * h * h)); r.append(w @ x / w.sum(1, keepdim=True))
        r = torch.cat(r); m = (r - q).norm(dim=1).max(); q = r
        if m < 1e-4: break
    return q
def peaks(x, h, ratio=1.25):
    """points x (n x 3, noise 1) -> places of the peaks, label of each point. Peaks that do not stand 1.25 times above the pass to a higher one are joined across that pass"""
    q = climb(x, h).cpu().numpy(); C, lab = [], np.zeros(len(q), int)
    for i, p in enumerate(q):
        d = [np.linalg.norm(p - c) for c in C]
        if d and min(d) < .15 * h: lab[i] = int(np.argmin(d))
        else: C.append(p); lab[i] = len(C) - 1
    C = np.array(C); D = dens(torch.tensor(C, dtype=torch.float32, device=dev), x, h).cpu().numpy(); par = np.arange(len(C)); live = list(range(len(C)))
    # height of the pass between two peaks: over a graph of the points, the best lowest density along a path (union of points from high to low)
    n = len(x); dx = dens(x, x, h).cpu().numpy(); nb = torch.cat([torch.cdist(c, x).topk(13, largest=False).indices for c in torch.split(x, 2000)]).cpu().numpy(); root = np.full(n, -1); up = {}; order = np.argsort(-dx)
    def find(i):
        while root[i] != i: root[i] = root[root[i]]; i = root[i]
        return i
    top = {}; final = {}
    for i in order:
        root[i] = i; top[i] = i
        for j in nb[i]:
            if root[j] < 0: continue
            a, b = find(i), find(j)
            if a == b: continue
            hi, lo = (a, b) if dx[top[a]] >= dx[top[b]] else (b, a)
            if dx[top[lo]] >= ratio * dx[i] and top[lo] != i: final[top[lo]] = dx[i]; up[top[lo]] = top[hi]; root[lo] = hi
            else: root[lo] = hi; up.setdefault(top[lo], top[hi])
    keep = [t for t in final] + [order[0]]; pk = np.array([lab[t] for t in keep])                      # peaks by the point nearest their top
    def master(t):
        while t not in keep: t = up[t]
        return t
    L = np.full(n, -1); best = {}
    for c in range(len(C)): m = np.flatnonzero(lab == c); best[c] = master(m[np.argmax(dx[m])]) if m[np.argmax(dx[m])] in up or m[np.argmax(dx[m])] in keep else None
    for c, t in best.items(): L[lab == c] = keep.index(t) if t is not None else -1
    return C[pk], L, D[pk]
T = lambda x: torch.tensor(np.asarray(x), dtype=torch.float32, device=dev)
def both(x, h, block=100):
    P, L, D = peaks(T(x), h); s = np.arange(len(x)) // block % 2; H = [peaks(T(x[s == k]), h)[0] for k in (0, 1)]; near = np.array([[np.linalg.norm(q - p, axis=1).min() for q in H] for p in P]); return P, L, D, near
if __name__ == "__main__":
    a, b = slim(); av = (a + b) / 2; N = np.cov(((a - b) / 2).T); w, v = np.linalg.eigh(N); W = v / np.sqrt(w); un = np.linalg.inv(W); x = av @ W; n = len(x); print("noise of the average in levels", np.sqrt(w)[::-1], "| spread of the list in units of the noise", np.sqrt(np.linalg.eigvalsh(np.cov(x.T)))[::-1])
    rng = np.random.default_rng(1); one = rng.multivariate_normal([0] * 3, np.cov(x.T), n); c7 = np.r_[[[0, 0, 0]], 6 * np.r_[np.eye(3), -np.eye(3)]]; sev = c7[rng.integers(0, 7, n)] + rng.normal(size=(n, 3)) * np.hypot(1.5, 1)
    for nm, y, want in (("one normal cloud", one, 1), ("seven round clouds", sev, 7)): P, L, D, near = both(y, 1.); ok = near.max(1) < 1.5; print(f"CONTROL, made by us, {nm}: {ok.sum()} clumps in both halves ({len(P)} peaks), wanted {want}")
    for h in (.8, 1.25): P, L, D, near = both(x, h); print(f"averaged SLIM, width {h}: {(near.max(1) < 1.5).sum()} clumps in both halves, {len(P)} peaks")
    P, L, D, near = both(x, 1.); ok = near.max(1) < 1.5; print(f"averaged SLIM, width 1: {ok.sum()} clumps in both halves, {len(P)} peaks; points with a peak that failed: {np.isin(L, np.flatnonzero(~ok)).mean():.3f}, unplaced {(L < 0).mean():.3f}")
    o = [i for i in np.argsort([-(L == i).sum() for i in range(len(P))]) if ok[i]]; new = np.full(n, -1); 
    for r, i in enumerate(o):
        m = L == i; new[m] = r; c = np.cov(x[m].T) - np.eye(3); s = np.sqrt(np.clip(np.linalg.eigvalsh(c), 0, None))[::-1]; f = "not told" if s[0] < .5 else "round" if s[2] / s[0] > .6 else "long" if s[1] / s[0] < .5 else "flat" if s[2] / s[1] < .5 else "between"
        print(f"  clump {r+1}: share {m.mean():.3f}, place in the colours of SLIM 0 {(P[i] @ un + RAW).round(0) if (RAW := np.fromfile('viewer/composites/series/slim-0.rgb', np.uint8).reshape(-1, 3)[:n].mean(0)) is not None else ''}, spreads less noise {s} (noise 1) -> {f}")
    g = new >= 0; k = new.max() + 1
    if k > 1:
        tab = np.array([np.bincount(new[p][new[p] >= 0], minlength=k) for p in np.array_split(np.arange(n), 20)]); c = chi2_contingency(tab); print("ORDER (i) shares in 20 stretches of time: chi-square %.0f with %d, p %.2g; lowest and highest share of each clump" % (c[0], c[2], c[1]), [(round(float(q.min()), 2), round(float(q.max()), 2)) for q in (tab / tab.sum(1, keepdims=True)).T])
        for lag in (1, 2, 3): u = g[:-lag] & g[lag:]; t = np.zeros((k, k)); np.add.at(t, (new[:-lag][u], new[lag:][u]), 1); c = chi2_contingency(t); print(f"ORDER (ii) clump at i against clump at i+{lag}: chi-square {c[0]:.0f} with {c[2]}, p {c[1]:.2g}; same clump {np.trace(t)/t.sum():.3f}, by chance {(t.sum(0) @ t.sum(1)) / t.sum()**2:.3f}")
