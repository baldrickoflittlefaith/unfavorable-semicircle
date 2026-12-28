"""The library in the restored sound.   PY after.py WORK > after.txt"""
from common import *; import restore_lib as rl; from scipy.signal import butter, sosfiltfilt, resample_poly
F = np.fromfile(W + "lib.dll", "u1").astype(float); T64 = F[:len(F) // 64 * 64].reshape(-1, 64)[:, ::-1].ravel(); N = 34544; fs = N / B; rg = np.random.default_rng(4); n = 3880; so = butter(6, 2250, "low", fs=fs, output="sos"); RP = rg.integers(0, len(F) - n - 9, 1000); D = np.array([np.diff(F[p:p + n + 1]) for p in RP]); D /= np.sqrt(np.maximum((D ** 2).sum(1), n * 100.))[:, None]
def lk(v, G, p): d = np.diff(G[p:p + n + 1]); return float(d @ v / np.sqrt(v @ v * max(d @ d, n * 100.)))
def test(nm, t, ms_):
    y = sosfiltfilt(so, t); h = hw = 0; z = []
    for i, m in enumerate(ms_):
        b = C0 + 5000 * (P0 + m * B); p = int(np.floor(b)) + 10; best = None
        for s in (-.5, 0, .5):
            u = i * N + (p - b + s + np.arange(n + 1)) / 5000 * fs - .5; j = np.floor(u).astype(int); f = u - j; j = np.clip(j, 0, len(y) - 2); v = np.diff(y[j] * (1 - f) + y[j + 1] * f); q = lk(v, F, p); best = max(best or (-1,), (q, s), key=lambda a: a[0]); 
            if best[1] == s: V = v
        o = max((D @ V).max() / np.sqrt(V @ V), lk(V, F, p - 7), lk(V, F, p + 7)); h += best[0] > o; w = lk(V, T64, p); hw += w > max((D @ V).max() / np.sqrt(V @ V), lk(V, T64, p - 7), lk(V, T64, p + 7)); z.append(best[0])
    print(f"{nm}: library heard in {h} of {len(ms_)} places = {h / len(ms_):.1%}; blocks of 64 turned {hw}; middle likeness {np.median(z):.3f}", flush=True); return np.array(z)
Ta = np.load(W + "tapeA.npy").astype(float); Tb = np.load(W + "tapeB.npy").astype(float); mb = np.load(W + "mb.npy"); full = np.arange(-1, 615); z = test("reading A restored", Ta, full); print("   by tenths of A:", " ".join(f"{v.mean():.2f}" for v in np.array_split(z, 10))); test("reading B on the right side", Tb, mb)
Rr = np.array(A[:, 1], float); one = {}
for a, b, u, v, d, s in [l.split() for l in list(open(H + "/placed.tsv"))[1:]]:
    for k in range(int(a), int(b) + 1):
        m = float(u) + (k - int(a)) * (1 - 2 * int(d))
        if s != "OPEN" and m <= 614 and m % 1 == 0: one.setdefault(int(m), (k, int(d)))
test("the same places, one copy as posted", np.concatenate([rl.block(Rr, *one[m]) for m in full]), full)
S = np.array(A[:, 0], float) - Rr; c_ = []
for k, m, d in [(int(a) + i, int(round(float(u) + i * (1 - 2 * int(d)))), int(d)) for a, b, u, v, d, s in [l.split() for l in list(open(H + "/placed.tsv"))[1:]] if s != "OPEN" and float(u) <= 614 and float(u) % 1 == 0 for i in range(int(b) - int(a) + 1)]:
    y = rl.block(Rr, k, d); a = Ta[(m + 1) * N:(m + 2) * N]; y = np.diff(y); a = np.diff(a); r = y - (y @ a) / (a @ a + 1e-12) * a
    if np.std(r) > .5 * np.std(a): c_.append(np.corrcoef(r, np.diff(rl.block(S, k, d)))[0, 1])
c_ = np.array(c_); print(f"blocks where the right side holds more than A (rest over half of A's height, by slopes): {len(c_)}; the rest is S of the same moment (likeness over 0.5 or under -0.5) in {np.sum(np.abs(c_) > .5)}; middle likeness {np.median(c_):.2f}")
