"""Test P of CHECKS.txt.   nice python3 -B levels.py RECOVER.webm RECOVER.mp4 > levels.txt"""
import sys, subprocess, resource, numpy as np
from scipy.ndimage import median_filter
resource.setrlimit(resource.RLIMIT_AS, (3 << 30,) * 2); np.set_printoptions(legacy="1.25", linewidth=230); rng = np.random.default_rng(5); T = []
U = np.arange(.0012, .0040, .000002)
def unit(h):
    e = np.abs(h[:, None] / U - np.round(h[:, None] / U)) ; e = np.sqrt((e ** 2).mean(0)); return U[e.argmin()], e.min()
for n, p, off in (("copy here", sys.argv[1], 0), ("archive's copy", sys.argv[2], 1601)):
    L = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", p, "-vn", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2).astype(float)[:, 0]
    r = np.mean([L[531 + off + j * 76265:531 + off + (j + 1) * 76265] for j in (1, 2)], 0); w = 353; g = 88
    m = median_filter(r, w); d = np.zeros(len(r)); d[g + w // 2:-g - w // 2] = m[2 * g + w - 1:] - m[:-(2 * g + w - 1)]
    a = np.abs(d) > .0012; e = np.flatnonzero(np.diff(np.r_[0, a.astype(int), 0])); cut = [int(u + np.abs(d[u:v]).argmax()) for u, v in zip(e[::2], e[1::2])]
    # finer place of each cut: the steepest change over 12 samples nearby
    f = np.convolve(r, np.ones(12) / 12, "same"); fine = []
    for c in cut: s = np.arange(max(12, c - 120), min(len(r) - 12, c + 120)); fine.append(int(s[np.abs(f[s + 8] - f[s - 8]).argmax()]))
    b = [150] + fine + [len(r) - 150]; h = np.array([np.median(r[u + 60:v - 60]) for u, v in zip(b, b[1:])]); t = np.array(fine) / 44.1; T.append(t)
    print("=====", n, "| flats", len(h)); print("cuts, ms", t.round(2).tolist()); print("flats, thousandths", (h * 1000).round(2).tolist())
    k = ~np.isnan(h); lo_, hi_ = np.array(b[:-1])[k], np.array(b[1:])[k]; h = h[k]
    one = h[[v / 44.1 < 1216 for v in hi_]]; two = h[[u / 44.1 > 1210 and v / 44.1 < 1604 for u, v in zip(lo_, hi_)]]
    for name, q in (("both slopes", np.r_[one, two]), ("first slope", one), ("second slope", two)):
        u, e_ = unit(q); lo = [(one.min(), one.max())] * len(one) + [(two.min(), two.max())] * len(two); lo = lo if name[0] == "b" else (lo[:len(one)] if name[0] == "f" else lo[len(one):])
        ch = np.array([unit(np.array([rng.uniform(x, y) for x, y in lo]))[1] for _ in range(3000)]); print("P1.", name, len(q), "flats, unit %.6f = 1/%.1f, mean miss %.3f of a unit | random heights as near: %.2f%% of 3,000, nearest %.3f |" % (u, 1 / u, e_, 100 * (ch <= e_).mean(), ch.min()), (q / u).round(2).tolist())
    S = np.exp(np.arange(np.log(.4), np.log(10), .0004)); st = lambda t: np.abs(np.exp(2j * np.pi * t[:, None] / S).mean(0)); s = st(t); ch = [st(np.sort(rng.uniform(0, 1729, len(t)))).max() for _ in range(300)]
    print("P2. best clock %.3f ms, strength %.3f | random moments as high: %.1f%% of 300" % (S[s.argmax()], s.max(), 100 * np.mean(np.array(ch) >= s.max())))
q = [min(abs(T[1] - x)) for x in T[0]]; print("difference of the copies' moments, ms: middle %.2f, list" % np.median(q), np.round(q, 2).tolist())
