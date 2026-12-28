"""M: the first third of BREADTH 0 as edges turned about blue, each colour holding x, y or z.   nice PYTHON -B analysis/breadth-point/mixed.py WORK > analysis/breadth-point/mixed.txt"""
import numpy as np, sys, itertools; sys.path.insert(0, "analysis/breadth-point"); from spin import frames, END, STEP, L
W = sys.argv[1]; CEN = np.array([111.2, 107., 109.]); rng = np.random.default_rng(0); PM = np.array(list(itertools.permutations(range(3))))
def turned(e, t, sg=1):                                    # e (..., 3) at angles t -> (..., n, 3)
    c, s = np.cos(t), np.sin(t) * sg; x, y, z = e[..., 0:1], e[..., 1:2], e[..., 2:3]; return np.stack([c * x - s * y, s * x + c * y, np.broadcast_to(z, np.broadcast_shapes(z.shape, t.shape))], -1)
def back(p, t, sg=1): c, s = np.cos(t), np.sin(t) * sg; return np.stack([c * p[..., 0] + s * p[..., 1], -s * p[..., 0] + c * p[..., 1], p[..., 2]], -1)
def fit(o, t, sg=1):
    """best x0 y0 z0 for one end: started from every frame read as clean or in any of the 6 orders, then least squares with each colour on its nearest number"""
    cand = np.concatenate([back(o[:, p], t, sg) for p in PM]); d = np.abs(o[None, :, :, None] - turned(cand, t, sg)[:, :, None, :]).min(-1); e = cand[np.minimum(d, 6).sum((1, 2)).argmin()]; c, s = np.cos(t), np.sin(t) * sg; one = np.ones_like(t); z0 = 0 * t
    B = np.stack([np.stack([c, -s, z0], -1), np.stack([s, c, z0], -1), np.stack([z0, z0, one], -1)], 1)          # frame x coordinate x 3
    for _ in range(4):
        d = np.abs(o[:, :, None] - turned(e, t, sg)[:, None]); a = d.argmin(-1); w = d.min(-1) < 6
        if w.sum() < 6: break
        i, ch = np.nonzero(w); X = B[i, a[i, ch]]; e = np.linalg.lstsq(np.r_[X, 1e-3 * np.eye(3)], np.r_[o[i, ch], 1e-3 * e], rcond=None)[0]
    return e
def run(P, g, c, start, bands, N=16, sg=1, perm=None, ax=2, keep=False):
    k = g - start; b = k // N; st = k % N; o = (P - CEN)[:, [(ax + 1) % 3, (ax + 2) % 3, ax]]; lim = np.searchsorted(k, np.arange(bands.start, bands.stop + 1) * N); r = []; full = []
    for j, (u, v) in enumerate(zip(lim[:-1], lim[1:])):
        s = st[u:v] if perm is None else perm[j][st[u:v]]; t = 2 * np.pi * (s + STEP[c[u:v]]) / N; f = np.arange(u, v)
        for end in (0, 1):
            m = END[c[u:v]] == end; x, th, fr = o[u:v][m], t[m], f[m]; h = np.arange(len(x)) // 2 % 2 == 0 if len(x) > 7 else np.ones(len(x), bool)
            e = fit(x[h], th[h], sg); d = np.abs(x[~h][:, :, None] - turned(e, th[~h], sg)[:, None]).min(-1); r.append((L(e), (d < 3).sum(), d.size))
            if keep: E = fit(x, th, sg); T = turned(E, th, sg); full.append((j + bands.start, end, E, fr, T, np.abs(x[:, :, None] - T[:, None])))
    r = np.array(r); big = r[:, 0] > 30; return r[:, 1].sum() / r[:, 2].sum(), r[big, 1].sum() / max(r[big, 2].sum(), 1), int(big.sum()), full
if __name__ == "__main__":
    P, g, c = frames(0); A = slice(0, 3036); q = run(P, g, c, 1, A, keep=True); print(f"FIRST PART, bands 0 to 3035: within 3 levels {q[0]:.3f}; ends over 30 levels out ({q[2]}): {q[1]:.3f}", flush=True)
    full = q[3]; q2 = run(P, g, c, 1, slice(4000, 7000), keep=True); print(f"clean part, bands 4000 to 6999, the same program: {q2[0]:.3f}; far ends ({q2[2]}) {q2[1]:.3f}", flush=True)
    for nm, k in (("faces shuffled in the band", dict(perm=np.argsort(rng.random((3036, 16)), 1))), ("bands started 8 faces later", dict(start=9)), ("17 steps", dict(N=17)), ("the other way round", dict(sg=-1)), ("turned about red", dict(ax=0))):
        z = dict(k); s = z.pop("start", 1); sl = slice(0, 48570 // z.get("N", 16)); x = run(P, g, c, s, sl, **z); print(f"   control, {nm:30s} {x[0]:.3f}; far ends ({x[2]}) {x[1]:.3f}", flush=True)
    for nm, F in (("first part", full), ("clean part", q2[3])):
        fr = np.concatenate([x[3] for x in F]); T = np.concatenate([x[4] for x in F]); d = np.concatenate([x[5] for x in F]); o = np.argsort(fr); fr, T, d = fr[o], T[o], d[o]; apart = np.min([np.abs(T[:, 0] - T[:, 1]), np.abs(T[:, 1] - T[:, 2]), np.abs(T[:, 0] - T[:, 2])], 0) > 8; ok = apart & (d.min(-1) < 4).all(1); a = d.argmin(-1)
        print(f"{nm}: frames whose three numbers can be told apart {apart.sum()}, all three colours found {ok.sum()}"); print("   red, green, blue (rows) hold x, y, z:", np.array([[np.mean(a[ok, ch] == j) for j in range(3)] for ch in range(3)]).round(3).tolist()); n = a[ok] @ [9, 3, 1]; u, m = np.unique(n, return_counts=True); print("   together:", {"".join("xyz"[int(v)] for v in (y // 9, y // 3 % 3, y % 3)): round(float(k / ok.sum()), 3) for y, k in sorted(zip(u, m), key=lambda z: -z[1])})
        if nm == "first part":
            np.savez(f"{W}/mixed.npz", fr=fr, a=a, ok=ok, T=T, E=np.array([x[2] for x in F]).reshape(-1, 2, 3)); far = L(P[fr] - CEN) > 95; print(f"   frames over 95 levels from the middle: {far.sum()}; their fitted corner within 90 levels: {np.mean(L(T[far]) < 90):.3f}; all three colours within 4 levels of one of its numbers {np.mean((d[far].min(-1) < 4).all(1)):.3f}")
            pl = np.min([np.abs(T[:, 0] - T[:, 1]), np.abs(T[:, 1] - T[:, 2]), np.abs(T[:, 0] - T[:, 2])], 0); raw_ = P[fr] - CEN; pr = np.min([np.abs(raw_[:, 0] - raw_[:, 1]), np.abs(raw_[:, 1] - raw_[:, 2]), np.abs(raw_[:, 0] - raw_[:, 2])], 0); out = L(T) > 40; print(f"   corners over 40 levels out: within 3 levels of a plane of equal colours as sent {np.mean(pr[out] < 3):.3f}, after putting the numbers back {np.mean(pl[out] < 3):.3f}")
