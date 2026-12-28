"""coordinator_check.py VIDEO : a second program on DUAL's noise. (1) the time after which each band returns, by plain correlation of the wave with itself;
(2) the share of the power on lines k*g +- m*s (g = one piece, s = one sentence), against the same comb at 400 other values of g."""
import subprocess, sys, numpy as np
r = 4000; x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", sys.argv[1], "-map", "0:a:0", "-af", "pan=mono|c0=c0", "-ar", str(r), "-f", "f32le", "-"], capture_output=True).stdout, "f4").astype(float)
print("seconds", len(x) / r); N = 60 * r; a0 = int(float(sys.argv[2]) * r); y = x[a0:a0 + N]; F = np.fft.rfftfreq(4 * N, 1 / r); Y = np.fft.rfft(y - y.mean(), 4 * N)
for lo, hi in ((.5, 8.4), (17.6, 130), (130, 400), (400, 1000), (17.6, 1000)):
    m = (F >= lo) & (F <= hi); up = 8; Z = np.zeros(4 * N * up // 2 + 1, complex); Z[:len(Y)] = np.where(m, abs(Y) ** 2, 0); ac = np.fft.irfft(Z); t = np.arange(len(ac)) / (r * up); q = (t > 1.17) & (t < 1.21); i = np.flatnonzero(q)[ac[q].argmax()]
    print("band %6.1f to %6.1f Hz: returns after %.2f ms, likeness %.3f" % (lo, hi, t[i] * 1e3, ac[i] / ac[0]))
P = abs(np.fft.rfft((y - y.mean()) * np.hanning(N))) ** 2; f = np.fft.rfftfreq(N, 1 / r); s = 1 / 1.19055; use = (f > 17.6) & (f < 1000); fu, pu = f[use], P[use]
def share(g):      # power weighted by nearness (0.04 Hz) to a line k*g + m*s, m within +-12; a comb this fine always catches some power, so only the comparison counts
    k = np.round(fu / g); m = np.round((fu - k * g) / s); return pu[(abs(fu - k * g - m * s) < .04)].sum() / pu.sum()
G = np.linspace(35, 50, 1501); v = np.array([share(g) for g in G]); o = np.argsort(-v)[:6]; print("best spacing of pieces:", [(round(G[j], 3), round(v[j], 3)) for j in o], "| at 42.727:", round(share(42.727), 3), "| middle of all 1,501: %.3f, 99%%: %.3f" % (np.median(v), np.quantile(v, .99)))
