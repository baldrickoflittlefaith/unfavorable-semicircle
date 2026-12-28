"""G of CHECKS.txt: were the times of the film rounded to milliseconds before frames were left out? nice PYTHON -B analysis/frame-rule/stamps.py > analysis/frame-rule/stamps.txt"""
from core import *
def ms(N, F, how="near", E=2.1, tb=1000):
    F = Fr(F); k = np.arange(N); a, b = k * tb * F.denominator * 2, 2 * F.numerator; t = {"near": (a + F.numerator) // b, "down": a // b, "up": -(-a // b), "exact": a / b}[how] * 30 / tb
    out = []; n = 0; lim = E + 1e-9
    for i, x in enumerate(t):
        if x >= n - lim: out.append(i); n += 1
    return np.array(out)
def signed(x, k1, k2, W, m=0):
    """as F: log distance at place k1 less at place k2, for the frames that differ. Positive: k2 is better"""
    n = min(len(x), len(k1), len(k2)); d1, d2 = (dict(zip(k[:n].tolist(), range(n))) for k in (k1, k2)); out = []
    for f in np.flatnonzero(k1[:n] != k2[:n]):
        r = [np.log(3 + np.linalg.norm(x[f] - x[a])) - np.log(3 + np.linalg.norm(x[f] - x[b])) for s in (-W, W) for a, b in [(d1.get(int(k1[f]) + s), d2.get(int(k2[f]) + s))] if a is not None and b is not None and a != b]
        if r: out.append((f, np.mean(r)))
    return np.array(out).reshape(-1, 2)
def tell(t, r, per):
    g = np.concatenate([[q[(q[:, 0] // per) == u, 1].mean() for u in np.unique(q[:, 0] // per)] for q in r if len(q)]) if any(map(len, r)) else np.zeros(0)
    if len(g) > 1: print(f"   {t}: {np.concatenate([q[:, 1] for q in r]).mean():+.4f}, {g.mean() / (g.std(ddof=1) / len(g) ** .5):+.1f} standard errors ({sum(map(len, r))} frames)", flush=True)
    else: print(f"   {t}: no frame differs")
br = [rd(f"brine/{i}") for i in range(16)]; Q = B22(); print("BRINE, D: positive = the first list is better than the exact one")
ex = ms(10000, "111/2", "exact"); assert (ex == fast(10000, "111/2", OLD)).all()
for h in ("near", "down", "up"):
    k = ms(10000, "111/2", h); n = min(len(k), 5407, len(ex)); f = np.flatnonzero(k[:n] != ex[:n]); r = [np.stack([f, D(x[f], ex[f], Q, 10000 * i) - D(x[f], k[f], Q, 10000 * i)], 1) for i, x in enumerate(br)]; tell(f"milliseconds, {h} ({len(k)} pictures kept, {len(f)} places differ)", r, 540)
def both(name, xs):
    ex, up = ms(32768, "31", "exact"), fast(32768, "31", Fr(2065, 1000) + Fr(1, 62)); print(name + ": positive = the second list is better")
    tell("all losses late (2.097) against all early (2.065)", [signed(x, ex, up, 512) for x in xs], 9600)
    for h in ("near", "down", "up"):
        k = ms(32768, "31", h); n = min(map(len, (k, ex, up))); e, l = (k[:n] == up[:n]).mean(), (k[:n] == ex[:n]).mean(); print(f"   milliseconds, {h}: {len(k)} pictures kept; equal to the early list in {e:.4f} of the frames, to the late one in {l:.4f}")
        tell("      against all late", [signed(x, ex, k, 512) for x in xs], 9600); tell("      against all early", [signed(x, up, k, 512) for x in xs], 9600)
    k = ms(32768, "31"); q = [signed(x, ex, up, 512) for x in xs]; e = [k[p[:, 0].astype(int)] == up[p[:, 0].astype(int)] for p in q]; a = np.concatenate(q)[:, 1]; e = np.concatenate(e); s = a[e].mean() - a[~e].mean(); R = np.random.default_rng(1)
    z = [(lambda p: a[p].mean() - a[~p].mean())(R.permutation(e)) for _ in range(1000)]; print(f"   losses early by the list ({e.sum()}) less the others ({(~e).sum()}): {s:+.4f}; the same shares at random reach {np.percentile(z, 99.7):+.4f} (3 standard errors), {np.mean(np.array(z) >= s):.3f} of them as much")
im = np.asarray(Image.open("analysis/brother-texture/brother-exact.png").convert("RGB")).astype(np.float32); im = im[::im.shape[0] // 512, ::im.shape[1] // 512].reshape(-1, 3); R = np.random.default_rng(7)
for h in ("exact", "near"): both(f"KNOWN: BROTHER's picture, times {h}", [np.round(im[i * 32768:(i + 1) * 32768][ms(32768, '31', h)] + R.normal(0, 1.5, (len(ms(32768, '31', h)), 3))).astype(np.float32) for i in range(8)])
both("CLEAN, first frame taken off", [rd(f"series/clean-{i}")[1:] for i in range(8)])
