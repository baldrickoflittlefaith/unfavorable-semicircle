"""Step 4g: the clock of step 4f on the grid of the samples. Run: python -B step4g.py PROGRAMFILE"""
from step4f import *
def clock(y):
    i = np.round(times(y) * SR * 2).astype(int) // 2; B = 60; N = B * SR; S = 0
    for a in range(0, 660, B): q = i[(i >= a * SR) & (i < (a + B) * SR)] - a * SR; h = np.bincount(q, minlength=N)[:N].astype(np.float64); S = S + np.abs(np.fft.rfft(h - h.mean())) ** 2 / max(len(q), 1)
    S = S[:6100 * B]; S = S / np.convolve(S, np.ones(601) / 601, "same"); k = np.arange(20 * B, 1500 * B); z = sum(np.maximum.reduce([S[k * m + d] for d in range(-m, m + 1)]) if m > 1 else S[k] for m in range(1, 5)); return round(float(z.max()), 1), round(k[z.argmax()] / B, 2)
x = moth()[:n]; print("MOTH left, right:", clock(x[:, 0]), clock(x[:, 1]), flush=True); rng = np.random.default_rng(6); print("noise:", [clock(play_(fwd(noise(n, 23, 6, rng), .99, .5), 10)) for _ in range(6)], flush=True)
pf = np.fromfile(sys.argv[1], "u1", count=1 << 23)[1 << 22:]
for name, b in (("compressed", np.frombuffer(zl.compress(pf.tobytes()), "u1")[1000:]), ("program", pf)):
    for r in (100, 300, 600, 1000):
        v = b[:int(680 * r)].astype(float); v -= v.mean(); s = v[(np.arange(n) / SR * r).astype(int)]; a = np.fft.irfft(np.fft.rfft(s) * (np.fft.rfftfreq(n, 1 / SR) > 100), n); print(f"{name} at {r} a second:", clock(play_(fwd(s / a.std(), .99, .5), 15)), flush=True)
