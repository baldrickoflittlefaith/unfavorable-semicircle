"""H of CHECKS.txt. nice PYTHON -B analysis/frame-rule/beside.py > analysis/frame-rule/beside.txt"""
from core import *
def grid(x):
    k = place(len(x), "31", cell_of(OLD, "31")); g = np.full((32768 + 4096, 3), np.nan, np.float32); g[k + 2048] = x; h = np.isnan(g[:, 0]); i = np.maximum.accumulate(np.where(h, 0, np.arange(len(g)))); return k, g[i]
O = [r * 512 + s for r in (-2, -1, 1, 2) for s in range(-2, 3)]
def feat(g, p, left, right):
    """row neighbours given, other rows round place p"""
    p = p + 2048; return np.concatenate([left, right] + [g[p + o] for o in O] + [np.ones((len(p), 1), np.float32)], 1)
def video(x):
    k, g = grid(x); G = {}; n = len(x); out = {}
    loss = np.flatnonzero(np.diff(k) == 2); loss = loss[(loss > 1100) & (loss < n - 1100)]               # the loss lies between frames loss and loss + 1 in the late list (2.097)
    # truth unknown: frame f = loss has place q (loss after it) in the late list, and q + 1 (loss before it) in the early list
    real = (loss, k[loss]); m = np.concatenate([loss[:-1] + s for s in (9, 12, 15, 18, 21)])
    # by hand, "after": frames m-1, m, m+2 (pixel m+1 taken out);  "before": frames m-1, m+1, m+2 (pixel m taken out). The middle one is judged; q = place of m
    sets = {"after": (x[m - 1], x[m], x[m + 2], k[m]), "before": (x[m - 1], x[m + 1], x[m + 2], k[m]), "real": (x[loss - 1], x[loss], x[loss + 1], k[loss])}
    half = lambda q: (q // 5120) % 2; W = {}
    for h in (0, 1):
        for t, s in (("after", 0), ("before", 1)): a, y, b, q = sets[t]; w = half(q) == h; A = feat(g, q[w] + s, a[w], b[w]); W[h, t] = np.linalg.solve(A.T @ A + 10 * np.eye(A.shape[1]), A.T @ y[w])
    for t, (a, y, b, q) in sets.items():
        L = np.zeros(len(q))
        for h in (0, 1):
            w = half(q) != h; e = {u: y[w] - feat(g, q[w] + s, a[w], b[w]) @ W[h, u] for u, s in (("after", 0), ("before", 1))}; v = (e["after"].var(0) + e["before"].var(0)) / 2; L[w] = np.clip(((e["before"] ** 2 - e["after"] ** 2) / v).sum(1) / 2, -10, 10)
        out[t] = L
    return out
def table(name, xs):
    print(name + ": for each video, sum over the losses / its standard error. Positive = the loss FOLLOWS the frame (cell 2.097, ffmpeg 2.8 to 3.4); negative = it PRECEDES it (cell 2.065, today's ffmpeg)")
    r = [video(x) for x in xs]; z = lambda v: v.sum() / (v.std(ddof=1) * len(v) ** .5)
    n = len(r[0]["real"]); print("   the real losses:", " ".join(f"{z(q['real']):+.1f}" for q in r), f"| all {z(np.concatenate([q['real'] for q in r])):+.1f}; mean {np.concatenate([q['real'] for q in r]).mean():+.4f} for each loss ({n} losses a video)")
    for t in ("after", "before"): print(f"   taken out by hand, {t}: ", " ".join(f"{z(q[t][:n]):+.1f}" for q in r), f"| all {z(np.concatenate([q[t][:n] for q in r])):+.1f}; mean {np.concatenate([q[t] for q in r]).mean():+.4f} for each loss")
    a, b, c = (np.concatenate([q[t] for q in r]).mean() for t in ("after", "before", "real")); print(f"   share of losses that follow the frame, by the means: {(c - b) / (a - b):.2f}", flush=True); return r
if __name__ == "__main__":
    im = np.asarray(Image.open("analysis/brother-texture/brother-exact.png").convert("RGB")).astype(np.float32); im = im[::im.shape[0] // 512, ::im.shape[1] // 512].reshape(-1, 3); R = np.random.default_rng(7)
    for E in (OLD, Fr(2068, 1000)): table(f"KNOWN: BROTHER's picture with E = {float(E)}", [np.round(im[i * 32768:(i + 1) * 32768][fast(32768, "31", E)] + R.normal(0, 1.5, (31713, 3))).astype(np.float32) for i in range(8)])
    table("CLEAN, first frame taken off", [rd(f"series/clean-{i}")[1:] for i in range(8)])
