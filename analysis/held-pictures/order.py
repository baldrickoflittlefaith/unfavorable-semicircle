"""python -B order.py > order.txt : mark 2 of CHECKS.txt."""
from lib import *
A2 = "packed/Second YouTube/♐%s.mp4"; O = "one-offs/second-channel/"
L = {"LANYARD": (A2 % "LANYARD", O + "♐LANYARD-s-H9-8YWU9c.mp4"), "RATE": ("packed/Stabilitory Newing/⊕RATE.mp4", "one-offs/stabilitory-newing/RATE.webm"), "HULL": (A2 % "HULL", O + "♐HULL-td2T8X1V8P4.webm"),
     "UPRIGHT": (A2 % "UPRIGHT", O + "♐UPRIGHT-9Uscgl8hMqI.webm"), "LOVE": (A2 % "LOVE", O + "LOVE-y7FTAXLzWzg.webm"), "CREM": (A2 % "CREM", O + "CREM-XCDr5WjuMbw.webm"), "CRIMP": (A2 % "CRIMP", O + "♐CRIMP-Oh5MZWl2S8o.webm"),
     "REDLOC": (A2 % "REDLOC", O + "REDLOC-xYmtkMeqjxk.webm"), "LONE": (A2 % "LONE", O + "LONE-k_HC_6gdnxk.webm"), "WINGSET": (A2 % "WINGSET", O + "WINGSET-AFsdkATR-Jk.webm"), "RETIO": (A2 % "RETIO", O + "RETIO-80pIrtSdFsU.webm"),
     "DELOCK": ("one-offs/first-channel/♐DELOCK-NtbGMcq_dbo.mp4", "CUT")}
rng = np.random.default_rng(1)
def fixed(d):
    n = np.arange(1, len(d) + 1); best = (0,)
    def top(x):
        o = (0,)
        for k in range(2, 13):
            s = np.bincount(n % k, x, k) / x.sum() * k; j = int(s.argmax()); z = (s[j] - 1) / (k - 1) ** .5      # an even spread of chance grows with the square root of k - 1
            if z > o[0]: o = (z, k, j, s[j] / k)
        return o
    t = top(d); c = np.mean([top(rng.permutation(d))[0] >= t[0] for _ in range(1000)]); return t, c
def returns(f):
    keep = [0]
    for i in range(1, len(f)):
        if np.abs(f[i].astype(np.int16) - f[keep[-1]]).mean() >= 1:
            keep.append(i)
            if len(keep) >= 4000: break
    k = np.array(keep)
    if len(k) < 30: return len(k), None
    p = f[k].reshape(len(k), -1).astype(np.float32); p -= p.mean(0); p /= np.sqrt((p ** 2).sum(1))[:, None] + 1e-9; top = int(.45 * len(p)); C = p @ p.T; N = len(p)
    idx = np.arange(1, top + 1)
    prof = lambda C: np.array([np.trace(C, int(q)) / (N - q) for q in idx])
    a = prof(C); ch = []
    for _ in range(200 if N < 1500 else 40): o = rng.permutation(N); ch.append(prof(C[o][:, o]).max())
    lim = np.quantile(ch, .99); hit = []
    for q in range(4, top - 5):
        w = a[max(0, q - 7):q + 6]
        if a[q - 1] == w.max() and a[q - 1] > lim and a[q - 1] - a[:q - 1].min() > lim: hit.append((q, round(float(a[q - 1]), 3), round(float(np.median(np.diff(k)) * q), 1)))
    return N, (lim, hit, k)
for name, (a, b) in L.items():
    res = []
    for tag, x in (("best copy", a), ("other copy", b)):
        f = load(x, "gray") if x != "CUT" else np.load(S / "cut/DELOCK.npy").mean(3).astype(np.uint8)
        lit = np.flatnonzero(f.reshape(len(f), -1).max(1) > 24); f = f[lit[0]:lit[-1] + 1]; d = np.abs(np.diff(f.astype(np.int16), axis=0)).mean((1, 2))
        n0 = lit[0]; t, c = fixed(np.r_[np.zeros(n0), d] if n0 else d); N, r = returns(f); res.append((t, c, r))
        print(f"{name:8s} {tag:10s} frames {n0}-{lit[-1]}; fixed distance {t[1]} at remainder {t[2]}: {100 * t[3]:.1f}% of the change, chance {100 * c:.1f}%; {N} pictures;", "too few" if r is None else f"chance limit {r[0]:.3f}; peaks (distance, likeness, about frames) {sorted(r[1], key=lambda z: -z[1])[:8]}", flush=True)
