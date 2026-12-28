"""Step 4f: slowly played data with held values, and the clock in the changes of level. Run: python -B step4f.py PROGRAMFILE TEXTFILE"""
import zlib as zl
from step2c import *
R = np.load(f"{W}/meas_c.npy"); o, e = summary(R[ODD]), summary(R[~ODD]); n = int(678.08 * SR)
def times(y): s = np.where(y > .5, 1, np.where(y < -.5, -1, 0)); i = np.flatnonzero(s); j = np.flatnonzero(np.diff(s[i]) != 0); return (i[j] + i[j + 1]) / 2 / SR
def clock(y):
    t = times(y); B = 60; fs = 16384; N = B * fs; S = 0
    for a in range(0, 660, B): q = t[(t >= a) & (t < a + B)] - a; h = np.bincount((q * fs).astype(int), minlength=N)[:N].astype(float); S = S + np.abs(np.fft.rfft(h - h.mean())) ** 2 / max(len(q), 1)
    S = S / np.convolve(S, np.ones(601) / 601, "same"); k = np.arange(20 * B, 2000 * B); z = sum(np.maximum.reduce([S[k * m + d] for d in range(-m, m + 1)]) if m > 1 else S[k] for m in range(1, 5)); return z.max(), k[z.argmax()] / B
def play_(x, db): return codec(np.stack([np.clip(10 ** (db / 20) * x, -1, 1)] * 2, 1), "vorbis")[:, 0]
def seg(z, T): return summary(np.array([measure(z[int((t - 2) * SR):int((t - 2) * SR) + NL], t) for t in T]))
if __name__ == "__main__":
    x = moth()[:n]; print("clock (height, rate): MOTH", [tuple(np.round(clock(x[:, k]), 1)) for k in (0, 1)], flush=True); rng = np.random.default_rng(5)
    print("noise", [tuple(np.round(clock(play_(fwd(noise(n, 23, 6, rng), .99, .5), 10)), 1)) for _ in range(6)], flush=True)
    pf = np.fromfile(sys.argv[1], "u1", count=1 << 23)[1 << 22:]; tx = np.fromfile(sys.argv[2], "u1", count=1 << 20); D = {"compressed": np.frombuffer(zl.compress(pf.tobytes()), "u1")[1000:], "program": pf, "text": tx}
    for name, b in D.items():
        for r in (40, 70, 100, 150, 300):
            v = b[:int(680 * r)].astype(float); v -= v.mean(); s = v[(np.arange(n) / SR * r).astype(int)]; a = np.fft.irfft(np.fft.rfft(s) * (np.fft.rfftfreq(n, 1 / SR) > 100), n); y = fwd(s / a.std(), .99, .5)
            q = min((cost(seg(play_(y, db), T[ODD][::2]), o), db) for db in (0, 5, 10, 15, 20)); z = play_(y, q[1]); m = seg(z, T[~ODD]); d = m - e; M = [abs(d[0]) <= .03, abs(np.log(m[1] / e[1])) <= .15, np.nanmedian(np.abs(d[2:43])) <= 2, (np.abs(d[43:]) <= 2).sum() >= 4]; c = clock(z); print(f"{name} at {r} a second: loudness {q[1]}, marks met {sum(M)} of 4 | {tell(m, e)} | clock {c[0]:.1f} at {c[1]:.2f}", flush=True)
