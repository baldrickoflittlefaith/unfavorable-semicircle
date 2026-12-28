"""Season 2: is there a row width at which the orange pixels touch more than chance allows? Planted drawings first.
Run from the project folder, with numpy, gcc and an empty scratch folder:  ST_TMP=SCRATCH python3 -B analysis/stated-shapes/width2.py"""
import sys, os, ctypes, subprocess, itertools, numpy as np
sys.path.insert(0, "analysis/straighten"); import st
H = "analysis/stated-shapes"; so = os.environ["ST_TMP"] + "/touch.so"
subprocess.check_call(["gcc", "-O3", "-march=native", "-shared", "-fPIC", "-o", so, H + "/touch.c"]); T = ctypes.CDLL(so).touch
WS = np.arange(5, 51); N = 150; NC = 2000
CUTS = np.array([c for k in range(4) for c in ((N,) * (3 - k) + p for p in itertools.combinations_with_replacement(range(5, N, 5), k))], np.int32)
def touching(X):
    """most touching orange pairs in neighboring rows, for each picture and width, over all ways to leave up to 3 places empty"""
    X = np.ascontiguousarray(X, np.uint8); o = np.zeros((len(X), len(WS)), np.int32)
    T(len(X), X.shape[1], X.ctypes.data_as(ctypes.c_void_p), len(CUTS), CUTS.ctypes.data_as(ctypes.c_void_p), len(WS), WS.astype(np.int32).ctypes.data_as(ctypes.c_void_p), o.ctypes.data_as(ctypes.c_void_p)); return o
def exchanged(x, rng, n):
    """orders that keep the lengths of the runs"""
    e = np.flatnonzero(np.diff(x)) + 1; b = np.split(x, e); a, c, out = b[0::2], b[1::2], []
    for _ in range(n):
        p, q = rng.permutation(len(a)), rng.permutation(len(c)); z = [None] * len(b); z[0::2] = [a[i] for i in p]; z[1::2] = [c[i] for i in q]; out.append(np.concatenate(z))
    return np.array(out)
def score(x, rng, n=NC):
    c = touching(exchanged(x, rng, n)); m, s = c.mean(0), c.std(0) + 1e-9; v = (touching(x[None])[0] - m) / s; b = ((c - m) / s).max(1)
    return WS[v.argmax()], v.max(), (1 + (b >= v.max()).sum()) / (n + 1), v
def drawing(k, W, rng):
    """150 places, W wide, 35 lit: shapes drawn in turn until 35 are lit, then the last ones trimmed"""
    h = -(-N // W); y, x = np.mgrid[:h, :W]; g = np.zeros((h, W), bool); inside = (y * W + x) < N
    for _ in range(200):
        cy, cx, r = rng.integers(h), rng.integers(W), rng.integers(1, 4); d = np.hypot(y - cy, x - cx); a, b = abs(y - cy), abs(x - cx)
        s = [d <= r, abs(d - r) < .6, np.maximum(a, b) == r, ((a == 0) | (b == 0)) & (d <= r + 1), (b == r) & (a <= r) | (a == 0) & (b <= r), (a == 0) & (b <= 2 * r),
             (b == 0) & (a <= 2 * r), (y - cy == x - cx) & (a <= 2 * r), (a <= 1) & (b <= r), (a <= r) & (b <= 1)][(k + rng.integers(2)) % 10] & inside & ~g
        need = 35 - g.sum(); i = np.flatnonzero(s.ravel())[:need]; g.ravel()[i] = 1
        if g.sum() == 35: break
    return g.ravel()[:N].astype(np.uint8)
_, t, _ = st.season(2); lag = t[:, 0] - (t[:, 1] - st.back(2)); beat = np.diff(np.sort(np.minimum(t[:, 0], t[:, 1] - st.back(2))))
def two_orders(x, rng):
    """the drawing as the two clocks would give it, each clock late by itself as in season 2"""
    m = len(x); s = np.cumsum(rng.choice(beat, m)); late = lambda v: np.where(rng.random(m) < (v > 0).mean(), rng.choice(v[v > 0], m), 0); f, l = s + late(lag), s + late(-lag)
    return x[np.argsort(f, kind="stable")], x[np.argsort(np.minimum(f, l), kind="stable")]
if __name__ == "__main__":
    rng = np.random.default_rng(20151225); found = clean = 0; print("delay between the clocks, middle of absolute values (s)", np.median(abs(lag)), " usual pause (s)", np.median(beat))
    print("drawing width missing | file order: width score chance | both clocks: width score chance | true order: width score chance | found")
    for k in range(40):
        W = int(rng.integers(6, 31)); x = drawing(k, W, rng); q = int(rng.integers(0, 4)); x = np.delete(x, rng.choice(N, q, replace=False)); a, b = two_orders(x, rng)
        A, B, O = score(a, rng), score(b, rng), score(x, rng); ok = A[2] < .01 and B[2] < .01 and A[0] == B[0] and abs(A[0] - W) <= 1; ck = O[2] < .01 and abs(O[0] - W) <= 1; found += ok; clean += ck
        print(k, W, q, "|", *("%d %.2f %.4f |" % r[:3] for r in (A, B, O)), "found" if ok else "-", "(true order: %s)" % ("found" if ck else "-"), flush=True)
    print("found with the uncertain order:", found, "of 40; with the true order:", clean, "of 40")
    if found < 20: print("Fewer than 20: cannot be decided. Season 2 is not scored."); sys.exit()
    for o in ("file", "best"):
        x = (st.season(2, o)[0][:, 0] > 200).astype(np.uint8); r = score(x, rng); print("season 2", o, "orange", x.sum(), "width %d score %.2f chance %.4f" % r[:3], "| next widths", WS[np.argsort(-r[3])][:6])
