"""C17: the whole chain, calculated, against BREADTH's edges in order.   nice PYTHON -B analysis/breadth-steps/chain.py BP BS > analysis/breadth-steps/chain.txt   (BS: clamp.npz from 2.79b, boxes.npy, noise.c of Blender for the table of its random numbers)   Leaves BS/chain.npz
Steps: start mesh (177 corners, from seed 1), Solidify 5 units with a clamp, Screw Z, Screw Y, Select Random 50% seed 2 and delete, Select Random 50% seed 4 and shrink to 0.57, delete four boxes."""
import numpy as np, sys, re; BP, BS = sys.argv[1:3]; sys.argv = ["", BP]; sys.path.insert(0, "analysis/breadth-model"); from cube import load, rot, T
PIVOT = True   # scale about the middle of the selection, as Blender does (the runs before C21: about zero)
F, r = load(); K = (1 << 48) - 1; t = open(BS + "/src/noise.c").read(); H = [int(x, 0) for x in re.findall(r"0x[0-9A-Fa-f]+|\d+", t[t.index("hash[512] = {") + 13:].split("}")[0])]
def draws(seed, n):
    """Blender's BLI_rng_new_srandom(seed) and n calls of BLI_rng_get_float"""
    g = lambda s: ((((((s & 0xffffffff) << 16) | 0x330E) * 0x5DEECE66D + 0xB) & K) >> 17) & 0xffffffff; s = g(seed + H[seed & 255]); s = g(s + H[s & 255]); X = (((s + H[s & 255]) & 0xffffffff) << 16) | 0x330E; out = np.empty(n)
    for i in range(n): X = (0x5DEECE66D * X + 0xB) & K; out[i] = (X >> 17) / 2 ** 31
    return out
Z = np.load(BS + "/clamp.npz"); e = Z["e"]; V1 = Z["v0.30"][:177]; SH = (Z["v0.30"][177:] - V1) * .3; NC = len(V1); n = 2 * NC; N = 256 * n; q = np.arange; BOX = np.load(BS + "/boxes.npy"); U, SHR = 20.99, .57
ROT = np.array([rot(1, j * T) @ rot(2, k * T) for j in range(16) for k in range(16)])
def screw(E, n): k, c = [x.ravel() for x in np.meshgrid(q(16), q(n), indexing="ij")]; i, s = [x.ravel() for x in np.meshgrid(q(len(E)), q(1, 16), indexing="ij")]; return np.concatenate([E, np.stack([k * n + c, (k + 1) % 16 * n + c], 1), E[i] + (s * n)[:, None]])
ALL = screw(screw(e, n), 16 * n)
def second(c): d = SH / c; l = np.linalg.norm(d, axis=1); return V1 + d * np.minimum(1, 5.0 / l)[:, None]
def chain(c, s2=2, s4=4, box=BOX, shr=SHR):
    p = np.einsum("kab,nb->kna", ROT, np.concatenate([V1, second(c)]) * U).reshape(-1, 3); k = draws(s2, N) >= .5; w = np.flatnonzero(k); sm = w[draws(s4, len(w)) < .5]; c0 = p[sm].mean(0) if PIVOT else 0.; p[sm] = c0 + (p[sm] - c0) * shr; k &= ~np.any([(p[:, 0] > b[0]) & (p[:, 0] < b[1]) & (p[:, 1] > b[2]) & (p[:, 1] < b[3]) for b in box], 0) if len(box) else True; g = k[ALL].all(1); return p[ALL[g]], ALL[g] % n >= NC, np.flatnonzero(g)
def common(O, C, off, band=60, lim=2.5):
    """longest common sequence of the lists of edges O and C, C's place = O's place + off +- band -> pairs"""
    n = len(O); W = 2 * band + 1; L = np.zeros((n + 1, W + 1), np.int16); hit = np.zeros((n, W), bool)
    for i in range(n):
        j = i + off + q(-band, band + 1); ok = (j >= 0) & (j < len(C)); X = C[np.clip(j, 0, len(C) - 1)]; m = np.minimum(np.maximum(np.linalg.norm(X[:, 0] - O[i, 0], axis=1), np.linalg.norm(X[:, 1] - O[i, 1], axis=1)), np.maximum(np.linalg.norm(X[:, 1] - O[i, 0], axis=1), np.linalg.norm(X[:, 0] - O[i, 1], axis=1))); hit[i] = ok & (m < lim)
        up = L[i, 1:]; dg = L[i, :-1] if False else L[i, :W]; best = np.maximum(np.r_[L[i, 1:W], 0], L[i, :W] + hit[i]); L[i + 1, :W] = np.maximum.accumulate(best)
    pairs = []; i, w = n, int(np.argmax(L[n, :W]))
    while i > 0:
        v = L[i, w]
        if w > 0 and L[i, w - 1] == v: w -= 1; continue
        if hit[i - 1, w] and L[i - 1, w] + 1 == v: pairs.append((i - 1, i - 1 + off + w - band)); i -= 1; continue
        i -= 1; w += 1
        if w >= W: break
    return np.array(pairs[::-1]).reshape(-1, 2)
if __name__ == "__main__":
    print("edges of the calculated object before the deletions:", len(ALL)); O = F[15033:]; res = []
    for c in np.arange(.14, .2101, .0025):
        C, cp, _ = chain(c); a = np.flatnonzero(cp.any(1)); a = a[a >= len(C) - 3000]; x = C[-700:]; m = common(O, x, len(x) - len(O), 150); res.append((len(m), round(float(c), 4), len(C)))
    print("clamp, common edges of the last 532, edges of the whole list:", [(b, a, l) for a, b, l in res]); c = max(res)[1]; best = [x for x in res if x[0] == max(res)[0]]; print("taken: clamp", c, "(equal best:", best, ")", flush=True)
    st = lambda C, cp: int(((cp.all(1)) & (np.linalg.norm(C, axis=2) < 9).all(1) & (q(len(C)) >= len(C) - 15565 + 4532) & (q(len(C)) < len(C) - 15565 + 10614)).sum())
    for nm, k in (("the chain", {}), ("CONTROL seed 3 for 2", dict(s2=3)), ("CONTROL seed 5 for 4", dict(s4=5)), ("CONTROL no boxes", dict(box=[]))):
        C, cp, w = chain(c, **k); m = common(F, C, len(C) - len(F), 150); d = m[:, 1] - m[:, 0] - (len(C) - len(F)); print(f"{nm:24s} edges {len(C)}; clean edges on one common sequence {len(m)} of {len(F)} = {len(m) / len(F):.4f}; shift of place {d.min()} to {d.max()}, at the start {d[0]}; small-small in the stretches {st(C, cp)}", flush=True)
        if not k: np.savez(BS + "/chain.npz", C=C, cp=cp, w=w, m=m, c=c)
