"""Is there any period in the order of SLIM's points? The marks are in CHECKS.txt, part 2.   nice PYTHON -B analysis/slim-order/periods.py > analysis/slim-order/periods.txt      (PYTHON with torch and scipy)"""
import sys, numpy as np, torch
from scipy.stats import norm, chi2
from scipy.ndimage import median_filter
raw = lambda n: np.fromfile(f"viewer/composites/{n}.rgb", np.uint8).reshape(-1, 3).astype(float); NAMED = [1, 3, 4, 5, 6, 15, 16, 17, 75, 80, 85, 90, 96, 256]; Z0, Z1 = 5.4, 4.5; dev = "cuda" if torch.cuda.is_available() else "cpu"
def slim():
    a, b = raw("series/slim-0"), raw("series/slim-3")[5850:]; a = a[:len(b)]; a, b = a - a.mean(0), b - b.mean(0); u, _, vt = np.linalg.svd(b.T @ a); return a, b @ (u @ vt)
def white(x): x = x - x.mean(0); w, v = np.linalg.eigh(np.cov(x.T)); return x @ v / np.sqrt(w)
def cross(a, b, K):
    """sum over i of a_i (x) b_(i+k), k = 0..K"""
    n = len(a); m = 1 << int(np.ceil(np.log2(2 * n))); fa, fb = np.fft.rfft(a, m, axis=0), np.fft.rfft(b, m, axis=0); return np.stack([np.fft.irfft(np.conj(fa[:, i]) * fb[:, j], m)[:K + 1] for i in range(3) for j in range(3)], 1)
def close(x, K, s=.5, perm=20):
    """N: z-score of the closeness for k = 1..K; and the per-point values for k up to 100"""
    n = len(x); X = torch.tensor(x, dtype=torch.float32, device=dev)
    def f(Y, k): return torch.exp(-((Y[k:] - Y[:-k]) ** 2).sum(1) / (2 * s * s))
    v = np.array([float(f(X, k).mean()) for k in range(1, K + 1)]); ks = np.random.default_rng(1).integers(1, K + 1, 60); g = torch.Generator().manual_seed(1); q = []
    for _ in range(perm): Y = X[torch.randperm(n, generator=g).to(dev)]; q += [(float(f(Y, int(k)).mean()), (n - k) ** .5) for k in ks]
    q, r = np.array(q).T; mu = np.average(q, weights=r ** 2); sd = np.std((q - mu) * r); return (v - mu) / sd * np.sqrt(n - np.arange(1, K + 1)), mu, sd, f(X, 1), lambda k: f(X, k).cpu().numpy()
def flat(z): return z - median_filter(z, 51, mode="nearest")
def judge(name, z, drift=True):
    """z for k = 1.. ; lists what passes"""
    y = flat(z) if drift else z; o = np.argsort(-y); hit = [int(i + 1) for i in o if y[i] > Z0]; near = [int(i + 1) for i in o if Z1 < y[i] <= Z0]; per = [p for p in hit if any(q * p <= len(y) and y[q * p - 1] > 3 for q in (2, 3))]
    print(f"  {name}: highest " + ", ".join(f"k {o[i]+1} ({y[o[i]]:.1f})" for i in range(3)) + f" | over {Z0}: {len(hit)} {hit[:12]}; of these PERIODS: {per[:12]} | not counted: {near[:6]} | named " + " ".join(f"{k}:{y[k-1]:.1f}" for k in NAMED if k <= len(y))); return per, hit
def run(name, x, pair=None, quiet=False):
    n = len(x); K = n // 2; w = white(x); C = cross(w, w, K)[1:]; k = np.arange(1, K + 1); c = C / (n - k)[:, None]; print(f"== {name}: {n} points", flush=True); out = {}
    out["A"] = judge("A  correlation with itself   ", c[:, [0, 4, 8]].sum(1) * np.sqrt((n - k) / 3)); t = (n - k) * (c ** 2).sum(1); zT = -norm.ppf(np.clip(chi2.sf(t, 9), 1e-300, 1)); out["T"] = judge("T  any straight-line relation", zT, False)
    N, mu, sd, _, f = close(w, K); out["N"] = judge("N  closeness                 ", N)
    if pair:
        a, b = white(pair[0]), white(pair[1]); 
        for nm, p, q in (("X  first against second later ", a, b), ("X  second against first later ", b, a)):
            u, _, v = np.linalg.svd(p.T @ q); c2 = cross(p, q @ (v.T @ u.T), K)[1:]; out[nm] = judge(nm, c2[:, [0, 4, 8]].sum(1) / np.sqrt(3 * (n - k)))
    F = (np.abs(np.fft.rfft(w, axis=0)) ** 2).sum(1) / n * 2; fr = np.arange(len(F)); ok = (fr >= 8) & (fr < n // 2); z = -norm.ppf(np.clip(chi2.sf(F, 6), 1e-300, 1)); o = [i for i in np.argsort(-z) if ok[i]][:3]; print("  P  frequencies: highest periods " + ", ".join("%.2f (%.1f)" % (n / i, z[i]) for i in o) + f" | over {Z0}: {int((z[ok] > Z0).sum())}")
    top = []
    for lag in range(1, 101):
        d = (f(lag) - mu) / sd
        for m in range(2, 101): cnt = np.bincount(np.arange(len(d)) % m, minlength=m); q = np.bincount(np.arange(len(d)) % m, d, m) / np.sqrt(cnt); j = int(q.argmax()); top.append((float(q[j]), lag, m, j))
    top.sort(reverse=True); print("  place-locked: highest (z, k, m, place) " + ", ".join("(%.1f, %d, %d, %d)" % t for t in top[:3]) + f" | over 6: {sum(t[0] > 6 for t in top)}", flush=True); return out
if __name__ == "__main__":
    a, b = slim(); av = (a + b) / 2; noise = np.cov(((a - b) / 2).T); shared = np.cov(av.T) - noise; sd3 = lambda c: np.sqrt(np.clip(np.linalg.eigvalsh(c), 0, None))[::-1].round(1); print("averaged SLIM: spread of the shared part", sd3(shared), "noise left in the average", sd3(noise), "levels; device", dev)
    run("SLIM 0 and 3 averaged", av, (a, b)); [run(f"SLIM {v}", raw(f"series/slim-{v}")) for v in range(4)]; rng = np.random.default_rng(4); L = np.linalg.cholesky(noise)
    for nm in ("series/breadth-1", "one-offs/stem"):
        P = raw(nm); h = len(P) // 2; P = P[h:h + len(av)]; P = P - P.mean(0); print("CONTROL", nm, "spread", sd3(np.cov(P.T)))
        run(f"CONTROL {nm}, no noise added", P); run(f"CONTROL {nm} (i), noise added by us", P + rng.normal(size=P.shape) @ L.T); w, v = np.linalg.eigh(np.cov(P.T)); ws, vs = np.linalg.eigh(shared); run(f"CONTROL {nm} (ii), brought to SLIM's spread, noise added by us", (P @ v / np.sqrt(w)) * np.sqrt(np.clip(ws, 0, None)) @ vs.T + rng.normal(size=P.shape) @ L.T)
    # how much could be missed: our own lists
    print("OWN TEST: averaged SLIM shuffled, a share q of points replaced by the point 5 before with fresh noise; found = A or N over", Z0, "at k = 5"); base = av
    for q in (.02, .03, .04, .05, .06, .07, .08, .1, .12, .15):
        fa = fn = 0
        for t in range(20):
            r = np.random.default_rng(100 + t); y = base[r.permutation(len(base))].copy(); i = np.flatnonzero(r.random(len(y)) < q); i = i[i >= 5]; y[i] = y[i - 5] + r.normal(size=(len(i), 3)) @ L.T * 2 ** .5; w = white(y); n = len(w)
            fa += (w[5:] * w[:-5]).sum() / np.sqrt(3 * (n - 5)) > Z0
            e = lambda k: np.exp(-((w[k:] - w[:-k]) ** 2).sum(1) / .5); null = np.concatenate([e(k) for k in range(20, 60)]); d = e(5); fn += (d.mean() - null.mean()) / null.std() * len(d) ** .5 > Z0
        print(f"  q {q:.2f}: A finds {fa} of 20, N finds {fn} of 20", flush=True)
