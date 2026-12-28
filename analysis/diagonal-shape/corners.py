"""Check 2d: wide threes only; does the nearest edge match run opposite or the same way?"""
import numpy as np; from common import *
rng = np.random.default_rng(2); K = 16; H = (.5, 1, 1.5, 2, 3, 4)
def wide(P): e = np.stack([L(P[:, i] - P[:, (i + 1) % 3]) for i in range(3)], 1); area = L(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0])); return area / np.maximum(e.max(1), 1e-9), e
def test(P, h, K=K):
    """-> threes, opposite, same-way, by k, share of threes with a partner, list of (later, earlier, edge, edge, opposite?)"""
    H0, e = wide(P); ok = H0 >= h; a, b = P, P[:, [1, 2, 0]]; has = np.zeros(len(P), bool); tab = []; found = []
    for k in range(1, K + 1):
        i = np.flatnonzero(ok[k:] & ok[:-k]) + k; j = i - k; d = lambda x, y: L(x[i][:, :, None] - y[j][:, None])
        o, s = np.maximum(d(a, b), d(b, a)).reshape(-1, 9), np.maximum(d(a, a), d(b, b)).reshape(-1, 9); short = np.minimum(e[i][:, :, None], e[j][:, None]).reshape(-1, 9)
        r = np.arange(len(i)); oi, si = o.argmin(1), s.argmin(1); om, sm = o[r, oi], s[r, si]; opp = om < sm; w = np.where(opp, oi, si); good = (np.minimum(om, sm) < short[r, w] / 4) & (np.maximum(om, sm) >= 2 * np.minimum(om, sm))
        tab.append((int((good & opp).sum()), int((good & ~opp).sum()))); has[i[good]] = has[j[good]] = True; found += [(int(x), int(y), int(q) // 3, int(q) % 3, bool(z)) for x, y, q, z in zip(i[good], j[good], w[good], opp[good])]
    t = np.array(tab); return int(ok.sum()), int(t[:, 0].sum()), int(t[:, 1].sum()), t, has[ok].mean() if ok.any() else 0., found
def mixed(P, h):
    """NO 5: corners 2 and 3 from other wide threes at most 8 places away in the list"""
    w = np.flatnonzero(wide(P)[0] >= h); out = P.copy(); n = len(w); pick = lambda: w[np.clip(np.arange(n) + rng.integers(1, 9, n) * rng.choice([-1, 1], n), 0, n - 1)]; out[w, 1] = P[pick(), 1]; out[w, 2] = P[pick(), 2]; return out
def show(nm, P, h): n, o, s, t, f, _ = test(P, h); print(f"  {nm:26s} h {h}: {n:6d} wide threes | opposite {o} : same-way {s} = {o / max(s, 1):.2f} | with a partner {f:.3f}", flush=True); return o / max(s, 1), t
if __name__ == "__main__":
    q = np.fromfile("viewer/composites/one-offs/cullet.rgb", np.uint8).reshape(-1, 3).astype(float); q = q[:len(q) // 6 * 6].reshape(-1, 6, 3)[:, :3]; g = turned(q, rng); pick = None; print("CULLET, first three of every six")
    for h in H:
        r = show("YES", q, h)[0]; r2 = show("half turned round", g, h)[0]
        if pick is None and r >= 3 and r2 < 1.3: pick = h
    print("SET ON CULLET: h =", pick); c = np.load(f"{W}/colours.npy"); T = c.reshape(-1, 3, 3); P = rgb(T)
    for h in H:
        print("---", h, "<- the one that counts" if h == pick else ""); t = show("DIAGONAL", P, h)[1]; print("     by k, opposite", t[:, 0].tolist(), "same-way", t[:, 1].tolist())
        for nm, X in (("NO 1 from frame 1", rgb(c[1:-2]).reshape(-1, 3, 3)), ("NO 2 from frame 2", rgb(c[2:-1]).reshape(-1, 3, 3)), ("NO 3 swapped, colour alike", rgb(swapped(T, rng))), ("NO 4 half turned round", turned(P, rng)), ("NO 5 mixed with neighbours", mixed(P, h))): show(nm, X, h)
