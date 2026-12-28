"""extra.py : two questions about the control (CHECKS.txt, added after 2c). Usage as control.py > extra.txt"""
from control import *
cp = Copy((0, "rar")); rng = np.random.default_rng(77); [fine(cp, n) for n in range(1, 7)]; LE = leftovers(cp, 60, rng)
fi = 30; k = np.arange(K_)[:, None] / R; dt = 1 / (R * fi); u = np.arange(-3 * fi, (K_ + 3) * fi) * dt; P = cp.p((k - u[None]) * R) / fi; w = 2 * np.pi * u / .012; C = [np.cumsum(P * f[None], 1) for f in (np.ones(len(u)), np.cos(w), np.sin(w))]
A_ = np.flatnonzero((u > -2 / R) & (u < 2.5 / R))[::2]; E_ = np.flatnonzero((u > (K_ - 2.5) / R) & (u < (K_ + 2.) / R))[::2]; WT = np.stack([np.stack([c[:, j] - c[:, i] for c in C], 1) for i in A_ for j in E_]); HI = np.linalg.inv(np.einsum("gki,kl,glj->gij", WT, cp.GB[2], WT, optimize=True))
def tone_cost(st): r = np.einsum("gki,k->gi", WT, st[2][0]); return (st[2][1] - np.einsum("gi,gij,gj->g", r, HI, r)).min()
st = cp.stats(cp.z); print("real loop, CLEAN 0: tone %.3f" % np.sqrt(tone_cost(st) / len(cp.t)), flush=True)
for kind in ("known words", "random texts"):
    for n in range(1, 7):
        if kind == "known words": T = [[ord(x) for x in p] for p in sorted({w_[i:i + n] for w_ in WORDS for i in range(len(w_) - n + 1)}) if n == 1 or len(key([ord(x) for x in p])) == n]; T = (T * 40)[:40] if len(T) < 40 else [T[i] for i in rng.permutation(len(T))[:40]]
        else: T = rng.choice(AL, (40, n)).tolist()
        g = o = b = 0; q = []
        for tx in T:
            v = np.array(tx, float) - 128; t0 = rng.uniform(-.5, .5) * W0 / n; N = int(round((cp.b - t0) * n / W0)) - int(rng.integers(0, 2)); s = cp.stats(cp.B @ (cp.loopmat(n, t0, N) @ v) + LE[rng.integers(len(LE))]); me = cost(cp, n, s, v)[:, 2].min(); ok = {m: min((cost(cp, m, s, t.astype(float) - 128)[:, 2].min() for k_, (c, t) in search(cp, m, s, 10).items() if k_ != key(tx)), default=np.inf) for m in range(1, 7)}; g += me < ok[n]; o += me < min(ok.values()); tc = tone_cost(s); b += tc < me; q.append(np.sqrt(tc / me))
        print("  %-12s %d characters: X1 right text first %.0f%% with the length given, %.0f%% open | X2 the plain tone fits better than the right text in %d of 40, its misfit is %.2f times that of the text (median), %.2f (least)" % (kind, n, 2.5 * g, 2.5 * o, b, np.median(q), min(q)), flush=True)
