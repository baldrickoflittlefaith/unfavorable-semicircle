"""first.py WORK OLDWORK NOISE.pkl : part 2f of CHECKS.txt. The first file against the clip of 150399, before and after the library is taken off; the clock of 2,400 at 1:48.8-1:51.0."""
import sys, os, pickle, numpy as np
WK, OLD, NOISE = sys.argv[1:4]; os.environ["B49999"] = OLD; os.environ.setdefault("W", "10"); sys.dont_write_bytecode = True; sys.path[:0] = ["../brill49999-signal", "../brill49999-package"]; sys.argv = ["waves.py", NOISE, OLD, "-"]
import waves as Q
from sym import *; import est
f = int(np.load(OLD + "/first.npy")) - 5.25; d = pickle.load(open(NOISE, "rb")); a = [r["a"] for k, r in d.items() if k.startswith("fa8ce465")][0][1600:, 0].astype(float); c, _ = Q.tobytes(a, "alaw"); g = 1132; n0 = int(np.load(OLD + "/stream_n0.npy")); fc = Q.flat(c)
def stream(x):
    est.x = x; w, s = fit(f, 200, 220); o = []
    for k in range(n0, int(112 * 2400 - f), 20000): n = f + np.arange(k, min(k + 20000, int(112 * 2400 - f))); o.append(np.c_[sfeat(n.astype(float)), np.ones(len(n))] @ w)
    return np.concatenate(o)
def coh(x, a_, b_, r):
    y = x[int(a_ * sr):int(b_ * sr)]; t = np.arange(len(y)) / sr; N = 2048; h = np.hanning(N); fr = np.fft.rfftfreq(N, 1 / sr); m = (fr > .1 * r) & (fr < .45 * r); y2 = y * np.exp(-2j * np.pi * r * t); X = []; Y = []
    for s in range(0, len(y) - N, N // 2): X.append(np.fft.fft(y[s:s + N] * h)); Y.append(np.fft.fft(y2[s:s + N] * h))
    X, Y = np.array(X), np.array(Y); k = np.flatnonzero(m); u = X[:, -k]; v = Y[:, -k]; z = np.abs((u * v.conj()).mean(0)) ** 2 / ((abs(u) ** 2).mean(0) * (abs(v) ** 2).mean(0)); return float(np.median(z))
L = 1200; T = {}
for nm, p in (("WebM", OLD), ("MP4", WK + "/m"), ("average", WK + "/v")):
    x = np.load(p + "/src.npy").astype(float); y = np.load((WK + "/w_clean_copi.npy") if p == OLD else p + "/clean_copi.npy").astype(float) if os.path.exists(WK + "/w_clean_copi.npy") or p != OLD else np.load(OLD + "/clean_copi.npy").astype(float)
    for lab, z in (("", x), (", library taken off", y)):
        v = stream(z); fv = Q.flat(v); r = []
        for k in range(1200, len(c) - L, L):
            t = fc[k:k + L]; best = max(range(-3, 4), key=lambda e: np.corrcoef(t, fv[g + k + e:g + k + e + L])[0, 1] if nm == "WebM" and not lab and False else -abs(e)); u = fv[g + k + best:g + k + best + L]
            if len(u) == L: r.append(np.corrcoef(t, u)[0, 1])
        T[nm + lab] = np.array(r); W_ = [coh(z, 148.8, 151, q) for q in np.r_[np.linspace(2300, 2390, 10), np.linspace(2410, 2500, 10)]] if len(z) > 151 * sr else [coh(z, 108.8, 111, q) for q in np.r_[np.linspace(2300, 2390, 10), np.linspace(2410, 2500, 10)]]
        print(f"{nm + lab}: likeness with the clip's bytes, {len(r)} blocks, middle {np.median(r):.3f}; 2,400 at 1:48.8-1:51.0: {coh(z, 108.8, 111, 2400.):.3f}, wrong rates up to {max(W_):.3f}; in the table 1:55-2:05: {coh(z, 115, 125, 2400.):.3f}", flush=True)
o = T["WebM"]
for k, v in T.items(): print(f"  {k}: higher than the old WebM in {(v > o).sum()} of {len(o)} blocks; middle {100 * (np.median(v) / np.median(o) - 1):+.1f} %")
