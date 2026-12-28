"""python random_test.py [N] : check 3 on H (L is H backwards with colours swapped)."""
import sys, numpy as np; sys.path.insert(0, "analysis/harvest-marks")
from common import *
N = int(sys.argv[1]) if len(sys.argv) > 1 else 10000; n = 700
grp = [(k, np.arange(n) % k) for k in range(2, 33)]
def longest(a, b, same):
    """longest common stretch of a and b; same: at different places."""
    best = 0; K = 9
    w = 1 << np.arange(K); x = np.convolve(a, w, "valid"); y = np.convolve(b, w, "valid"); d = {}
    for i, v in enumerate(y.tolist()): d.setdefault(v, []).append(i)
    al, bl = a.tolist(), b.tolist()
    for i, v in enumerate(x.tolist()):
        for j in d.get(v, ()):
            if same and j <= i: continue
            if i + best < n and j + best < n and al[i:i + best + 1] == bl[j:j + best + 1]:
                k = best + 1
                while i + k < n and j + k < n and al[i + k] == bl[j + k]: k += 1
                best = k
    return best
def stats(b, slow=True):
    b = b.astype(np.int64); q = runs(b); x = b - b.mean(); f = np.fft.rfft(x, 2048); ac = np.fft.irfft(np.abs(f) ** 2)[2:351] / (x @ x) * (n / (n - np.arange(2, 351)))
    P = np.abs(np.exp(-2j * np.pi * np.outer(1 / PER, np.arange(n))) @ x) ** 2 / (x @ x)
    o = {}; o["a runs"] = len(q); o["b longest run"] = q.max(); o["c likeness to itself"] = ac.max(); o["d single period"] = P.max()
    p = b.mean(); z = []; t = np.r_[0, np.diff(b) != 0].astype(int); tp = t.mean(); zt = []
    for k, g in grp:
        c = np.bincount(g, minlength=k)
        if k >= 5: z.append(np.abs((np.bincount(g, b) - c * p) / np.sqrt(c * p * (1 - p))).max())
        zt.append(np.abs((np.bincount(g, t) - c * tp) / np.sqrt(c * tp * (1 - tp))).max())
    o["e constant place"] = max(z); o["f places of changes"] = max(zt)
    if slow: o["g occurs twice"] = longest(b, b, True); o["g backwards"] = longest(b, b[::-1], False); o["g swapped"] = longest(b, 1 - b, False); o["g backwards, swapped"] = longest(b, 1 - b[::-1], False)
    lq = np.log(q); o["h next run"] = np.corrcoef(lq[1:], lq[:-1])[0, 1]; o["h run after next"] = np.corrcoef(lq[2:], lq[:-2])[0, 1]
    m = b.reshape(10, 70).mean(1); o["i drift"] = ((m - p) ** 2).sum() * 70 / (p * (1 - p))
    e = []
    for k in (1, 2, 3, 4, 5, 6, 7, 8):
        c = np.bincount(np.convolve(b, 1 << np.arange(k + 1), "valid"), minlength=1 << (k + 1)).reshape(-1, 2).astype(float)     # rows: the last k marks; columns: the next mark
        pr = np.where(c > 0, c / np.maximum(c.sum(1, keepdims=True), 1), 1); e.append(-(c * np.log2(pr)).sum() / c.sum())
    o["j predictability"] = -np.array(e)
    return o
PER = 1 / np.arange(1 / 350, .5 + 1e-9, 1 / 2800)
if __name__ == "__main__":
    t = stats(H); keys = list(t); rng = np.random.default_rng(20261224); res = {}
    for nm, fn in (("A", shufA), ("B", shufB)): res[nm] = [stats(fn(H, rng)) for _ in range(N)]
    # j: best of 8 orders, each in standard units of the A or B shuffles
    rows = []; J = {}
    for nm in "AB":
        for k in keys:
            v = np.array([s[k] for s in res[nm]], float); x = t[k]
            if k[0] == "j":
                mu, sd = v.mean(0), v.std(0) + 1e-12; J[nm] = ((x - mu) / sd).round(1).tolist(); v = ((v - mu) / sd).max(1); x = ((x - mu) / sd).max()
            if nm == "B" and k[0] in "ab": continue
            up = ((v >= x - 1e-12).sum() + 1) / (N + 1); p = min(1, 2 * min(up, ((v <= x + 1e-12).sum() + 1) / (N + 1))) if k[0] in "ah" else up
            rows.append([p, nm, k, x, np.median(v), np.percentile(v, 99), v.max()])
    for nm in "AB":
        R = sorted(r for r in rows if r[1] == nm); m = 0; print(f"\nagainst shuffle {nm}, {N} times, {len(R)} tests   (x: value; middle, 99% and highest of the shuffles; p; p corrected for {len(rows)} tests)")
        for r in R: 
            i = sorted(rows).index(r); m = max(m, min(1, r[0] * (len(rows) - i))); print("  %-22s %8.3f | %8.3f %8.3f %8.3f | p %.4f  corrected %.3f %s" % (r[2], r[3], r[4], r[5], r[6], r[0], m, "PASSES" if m < .01 else ""))
    x = H - H.mean(); f = np.fft.rfft(x, 2048); ac = np.fft.irfft(np.abs(f) ** 2)[:351] / (x @ x); o = ac[2:].argsort()[::-1][:8] + 2; print("\nbest shifts:", [(int(i), round(float(ac[i]), 3)) for i in o]); P = np.abs(np.exp(-2j * np.pi * np.outer(1 / PER, np.arange(n))) @ x) ** 2 / (x @ x); print("best periods:", [round(float(PER[i]), 2) for i in P.argsort()[::-1][:6]])
    print("j, orders 1 to 8, standard units above the shuffles:", J)
    q = runs(H); print("mean run in each quarter of the 183 runs:", [round(float(a.mean()), 2) for a in np.array_split(q, 4)], "| mean run by tenth of the row (changes there):", [int((np.diff(H[i:i + 70]) != 0).sum()) for i in range(0, 700, 70)])
