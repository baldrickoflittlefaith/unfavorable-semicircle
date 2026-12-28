"""bytes.py WORK LIBRARY.dll : part 2a and 2b of CHECKS.txt: are the copies alike, and the error per value on known bytes of jfxwebkit.dll."""
import sys, numpy as np
from scipy.signal import butter, sosfiltfilt, resample_poly
S = sys.argv[1] + "/"; F = np.fromfile(sys.argv[2], "u1").astype(float); sr = 44100
C = {k: np.load(S + f, mmap_mode="r")[:, 1] for k, f in (("WebM", "w.npy"), ("MP4", "m2.npy"), ("average", "v.npy"))}
bp = butter(4, (100, 2200), "band", fs=sr, output="sos"); hp = butter(2, 20, "high", fs=sr, output="sos")
def g(k, a, b, s): return sosfiltfilt(s, np.array(C[k][max(0, int((a - 1) * sr)):int((b + 1) * sr)], float))[int(min(a, 1) * sr):][:int((b - a) * sr)]
print("2a. likeness of the copies, 10 s each, 100-2,200 Hz, right side"); q = []
for t in range(0, 1310, 10): x, y = g("WebM", t, t + 10, bp), g("MP4", t, t + 10, bp); q.append((x @ y / np.sqrt((x @ x) * (y @ y)), 10 * np.log10(((x - y) ** 2).mean() / 2 / (x @ x / len(x)))))
q = np.array(q)
for nm, a, b in (("3:21-4:40", 201, 280), ("9:08-10:28", 548, 628), ("19:51-21:58", 1191, 1318), ("whole", 0, 1310)): z = q[int(np.ceil(a / 10)):b // 10]; print(f"  {nm}: middle {np.median(z[:, 0]):.4f}, lowest {z[:, 0].min():.4f}, at least 0.9 in {(z[:, 0] >= .9).sum()} of {len(z)}; error of one copy against the sound {np.median(z[:, 1]):.1f} dB")
def val(x, t): # x at times t (s) with sinc, x from time 0
    p = t * sr; i = np.floor(p).astype(int); fr = p - i; o = np.zeros(len(p))
    for j in range(-7, 9): o += x[np.clip(i + j, 0, len(x) - 1)] * np.sinc(fr - j) * np.cos(np.pi * (fr - j) / 17) ** 2
    return o
def feats(k, a, n): # n bytes from second a, 33 values at 10,000 a second about each
    x = g(k, a - .1 if a > .1 else a, a + n / 5000 + .1, hp); L = 2 * n + 40; v = val(x, .1 + (np.arange(L) - 20) / 10000); return np.stack([v[20 + j:20 + j + 2 * n:2] for j in range(-16, 17)], 1)
print("2b. error of a byte in steps of 255, filter learnt on even blocks of 2 s, tested on odd ones")
allr = {}
for nm, a, b, c0, s in (("2:12-3:20", 132, 200, 16362787, 1), ("4:44-9:04", 284, 544, 15963296, 1), ("15:06-16:30", 906, 990, 22377975, -1)):
    n = (b - a) * 5000; X = {k: feats(k, a, n) for k in C}; X["both side by side"] = np.c_[X["WebM"], X["MP4"]]; bl = np.arange(n) // 10000; best = None
    for d in range(-4, 5): # the exact byte, by the average, on learning blocks only
        y = F[c0 + s * 5000 * a + d + s * np.arange(n)]; tr = bl % 2 == 0; A = np.c_[X["average"][tr], np.ones(tr.sum())]; w = np.linalg.lstsq(A[::7], y[tr][::7], rcond=None)[0]; e = ((A @ w - y[tr]) ** 2).mean()
        if best is None or e < best[0]: best = (e, d)
    y = F[c0 + s * 5000 * a + best[1] + s * np.arange(n)]; te = bl % 2 == 1; res = {}
    for k, Z in X.items():
        A = np.c_[Z, np.ones(n)]; G = A[tr].T @ A[tr]; m = len(G) - 1; G[:m, :m] += np.eye(m) * tr.sum() * (Z.std() * .01) ** 2; w = np.linalg.solve(G, A[tr].T @ y[tr]); e = A @ w - y; res[k] = np.sqrt(np.bincount(bl, e ** 2) / np.bincount(bl))[1::2]; r = np.corrcoef(A[te] @ w, y[te])[0, 1]; allr.setdefault(k, []).append(e[te])
        print(f"  {nm} {k}: error {np.sqrt((e[te] ** 2).mean()):.2f}, middle of blocks {np.median(res[k]):.2f}, likeness {r:.4f}; spread of the bytes {y[te].std():.1f}")
    bs = np.minimum(res["WebM"], res["MP4"]); print(f"     byte offset {best[1]}; average lower than the better single copy in {(res['average'] < bs).sum()} of {len(bs)} blocks; both side by side in {(res['both side by side'] < bs).sum()}", flush=True)
r = {k: np.sqrt((np.concatenate(v) ** 2).mean()) for k, v in allr.items()}; print("  all together:", {k: round(float(v), 2) for k, v in r.items()}, "average against WebM: %+.1f %%" % (100 * (r["average"] / r["WebM"] - 1)))
