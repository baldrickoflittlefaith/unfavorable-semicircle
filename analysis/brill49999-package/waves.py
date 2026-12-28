"""TEST W of CHECKS.txt: season 15's noises, read back to bytes, laid on the right channel of the long BRILL 49999 read at 2,400 values a second.
usage: waves.py NOISE.pkl WORK OUT.pkl      WORK holds stream.npy and stream_n0.npy, first.npy of analysis/brill49999-signal (seq.py)"""
import sys, pickle, numpy as np
from scipy.ndimage import uniform_filter1d
noise, W, out = sys.argv[1:4]
v = np.load(W + "/stream.npy"); start = (int(np.load(W + "/stream_n0.npy")) + int(np.load(W + "/first.npy")) - 5.25) / 2400
FMT = {"8f9439bb": ("u8", 2), "d66ea459": ("s8", 1), "fa8ce465": ("alaw", 1), "d23dbbbe": ("s16", 1), "ff765913": ("s16", 1), "0ab8597b": ("u8", 2)}
b = np.arange(256); i = b ^ 0x55; m = (i & 15) << 4; e = (i & 0x70) >> 4; al = np.where(e == 0, m + 8, (m + 0x108) << np.maximum(e - 1, 0)); al = np.where(i & 0x80, al, -al) / 32768
TAB = {"u8": (b - 128) / 128, "s8": ((b + 128) % 256 - 128) / 128, "alaw": al}
def tobytes(x, fmt):
    if fmt == "s16": return np.clip(np.round((x * 128) % 256 - .5), 0, 255), 2           # high byte only, so every second byte
    t = TAB[fmt]; o = np.argsort(t); return o[np.clip(np.searchsorted((t[o][1:] + t[o][:-1]) / 2, x), 0, 255)].astype(float), 1
def flat(u, n=201): return u - uniform_filter1d(u, n)
def ncc(s, t):
    n = len(t); N = 1 << int(np.ceil(np.log2(len(s) + n))); t = t - t.mean(); c = np.fft.irfft(np.fft.rfft(s, N) * np.conj(np.fft.rfft(t, N)), N)[:len(s) - n + 1]
    a = np.r_[0, np.cumsum(s)]; q = np.r_[0, np.cumsum(s * s)]; return c / np.sqrt(np.maximum(q[n:] - q[:-n] - (a[n:] - a[:-n]) ** 2 / n, 1e-3) * (t @ t) + 1e-9)
def line(c, step, L=4800):
    """best places of all blocks; the start of file that most blocks agree on"""
    R = []; n = L // step
    for par in range(step):
        s = flat(v[par::step], 200 // step | 1); d = flat(c, 200 // step | 1)
        for k in range(0, len(d) - n + 1, n):
            r = ncc(s, d[k:k + n]); j = int(r.argmax()); sd = r.std(); R.append((par, k * step, j * step + par, j * step + par - k * step, r[j], r[j] / sd))
    g = np.array([r[3] for r in R]); cnt = [(np.abs(g - x) <= 3).sum() for x in g]; h = int(np.argmax(cnt)); on = [r for r in R if abs(r[3] - g[h]) <= 3]; return R, int(g[h]), on
if __name__ == "__main__":
    d = pickle.load(open(noise, "rb")); res = {}
    print(f"right channel: {len(v)} values, first at {start:.4f} s")
    todo = sorted((kv for kv in d.items() if 15 in kv[1]["seasons"]), key=lambda kv: not any(kv[0].startswith(k) for k in FMT))
    print(len(todo), "noises of season 15")
    for name, rec in todo:
        key = next((k for k in FMT if name.startswith(k)), None); fs = [FMT[key]] if key else [("u8", 1), ("alaw", 1)]
        for fmt, ch in fs:
            a = np.asarray(rec["a"], float)[1600:]; x = a.reshape(-1) if ch == 2 else a.reshape(len(a), -1)[:, 0]; c, step = tobytes(x, fmt)
            if len(c) < 9600 // step: print(name[:8], fmt, "too short"); continue
            for back in (0, 1):
                R, g, on = line(c[::-1].copy() if back else c, step); fit = [r for r in R if 0 <= g + r[1] <= len(v) - 4800]
                print(f"{name[:8]} {fmt:4s} {'backwards' if back else 'forwards '} {len(c) * step:7d} bytes, {len(R):3d} blocks; {len(on):3d} on one line of {len(fit):3d} that fit, file value 0 at {start + g / 2400:9.4f} s; score there median {np.median([r[4] for r in on]):.3f} = {np.median([r[5] for r in on]):.1f} sd; best single {max(r[4] for r in R):.3f}", flush=True)
                res[name[:8], fmt, back] = (R, g, on)
    pickle.dump(res, open(out, "wb"))
