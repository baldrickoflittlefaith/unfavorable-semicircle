"""LANYARD's whistle at 2,735 Hz. python -B whistle.py ; marks: CHECKS.txt, test 5."""
import sys; from lib import *; from scipy.signal import welch, butter, sosfiltfilt, hilbert
def sound(f, t=None):
    q = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate,channels", "-of", "csv=p=0", f], capture_output=True, text=True, stdin=subprocess.DEVNULL).stdout.strip().split("\n")[0].split(",")
    if len(q) < 2: return 0, None
    r, c = int(q[0]), int(q[1]); b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", *(["-t", str(t)] if t else []), "-i", f, "-map", "0:a:0", "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout; return r, np.frombuffer(b[:len(b) // (4 * c) * 4 * c], "f4").reshape(-1, c).astype(float)
def spec(x, r): f, p = welch(x, r, "hann", nperseg=r, noverlap=r // 2); return f, 10 * np.log10(p + 1e-20)
def peak(f, p, lo, hi):
    "highest place between lo and hi: pitch, height over the level 60 to 150 Hz beside it, width at half power"
    m = (f >= lo) & (f <= hi); i = np.where(m)[0][p[m].argmax()]; s = (abs(f - f[i]) >= 60) & (abs(f - f[i]) <= 150); a = i
    while a > 0 and p[a] > p[i] - 3: a -= 1
    b = i
    while b < len(p) - 1 and p[b] > p[i] - 3: b += 1
    return float(f[i]), float(p[i] - np.median(p[s])), float(f[b] - f[a])
def band(x, r, lo, hi): return hilbert(sosfiltfilt(butter(4, (lo, hi), "bandpass", fs=r, output="sos"), x))
def course(x, r, c, w, st=.05):
    z = band(x, r, c - w, c + w); n = int(st * r); m = len(z) // n; Z = z[:m * n].reshape(m, n); lev = 10 * np.log10((abs(Z) ** 2).mean(1) + 1e-14); q = Z[:, 1:] * np.conj(Z[:, :-1]); return lev, np.angle(q.sum(1)) * r / 2 / np.pi
def self_like(v, ok, lags):
    v = np.where(ok, v, np.nan); v = v - np.nanmean(v); o = []
    for k in lags: a, b = v[k:], v[:-k]; m = np.isfinite(a) & np.isfinite(b); o.append((a[m] * b[m]).sum() / np.sqrt((a[m] ** 2).sum() * (b[m] ** 2).sum()))
    return np.array(o)
rng = np.random.default_rng(7); LAGS = np.arange(3, 121)
def pattern(v, ok, name):
    h = len(v) // 2; out = []
    for a, b, n in ((0, len(v), "all"), (0, h, "first half"), (h, len(v), "second half")):
        q, o = v[a:b], ok[a:b]; s = self_like(q, o, LAGS); k = int(s.argmax()); m = len(q) // 5; mx = []
        for _ in range(500): t = rng.permutation(m); i = (t[:, None] * 5 + np.arange(5)).ravel(); mx.append(self_like(q[i], o[i], LAGS[2:]).max())
        i5 = np.arange(len(LAGS)) >= 2; k = int(np.where(i5, s, -9).argmax()); out.append((n, round(LAGS[k] * .05, 2), round(float(s[k]), 3), round(float(max(mx)), 3)))
    print(f"   {name}: distance in s, likeness, highest of 500 shuffled:", out, flush=True)
if __name__ == "__main__":
    C = {"archive of 2023": glob.glob(f"{P}/archive-org/unfavorable-semicircle-archive/extracted/*/Second YouTube/*LANYARD.mp4")[0], "earlier copy": one("*LANYARD*")}
    for n, f in C.items():
        r, x = sound(f); x = x[:, 0]; fr, p = spec(x, r); print(f"{n}: {r} a second, {len(x) / r:.2f} s"); print("   peak 2,725 to 2,745:", [round(v, 1) for v in peak(fr, p, 2725, 2745)], "| highest 2,600 to 2,850:", [round(v, 1) for v in peak(fr, p, 2600, 2850)], "| 2,400 to 2,600:", [round(v, 1) for v in peak(fr, p, 2400, 2600)], "(pitch, dB over the sides, width in Hz)")
        q = np.convolve(p, np.ones(5) / 5, "same"); m = (fr > 300) & (fr < 4500); i = [k for k in np.where(m)[0] if q[k] == q[k - 25:k + 26].max() and peak(fr, p, fr[k] - 3, fr[k] + 3)[1] >= 6]; print("   all peaks 6 dB or more, 300 to 4,500:", [tuple(round(v, 1) for v in peak(fr, p, fr[k] - 3, fr[k] + 3)) for k in i])
        S = [peak(*spec(x[a:a + 5 * r], r), 2700, 2770) for a in range(0, len(x) - 5 * r, 5 * r)]; print("   5-second pieces:", [(round(a, 0), round(b, 1), round(c, 0)) for a, b, c in S]); print(f"   {np.mean([b >= 10 and 2725 <= a <= 2745 for a, b, c in S]):.2f} of the pieces pass")
        c0 = peak(fr, p, 2700, 2770)[0]; lev, hz = course(x, r, c0, 20); nb, _ = course(x, r, 2900, 50); wide, _ = course(x, r, 2900, 900); ok = lev > np.median(lev) - 20; print(f"   level in 0.05 s: 10, 50, 90 of 100: {np.percentile(lev, (10, 50, 90)).round(1)}; silent steps {np.mean(~ok):.3f}; likeness with the neighbouring band {co(lev[ok], nb[ok]):.3f}; pitch 10, 50, 90 of 100: {np.percentile(hz[ok], (10, 50, 90)).round(1) + 0} Hz")
        print("   by 5 s, level less the neighbour's:", [round(float(np.median((lev - nb)[k:k + 100][ok[k:k + 100]])), 1) for k in range(0, len(lev) - 50, 100)])
        h, e = np.histogram(lev[ok], 24); g = np.convolve(h, [.25, .5, .25], "same"); pk = [k for k in range(1, 23) if g[k] >= g[k - 1] and g[k] > g[k + 1] and g[k] > .1 * g.max()]; print("   histogram of the level:", h.tolist(), "from %.1f to %.1f; peaks at" % (e[0], e[-1]), [round(float(e[k]), 1) for k in pk])
        pattern(lev, ok, "level"); pattern(hz, ok, "pitch"); pattern(nb, ok, "neighbouring band, level")
        t = np.arange(len(x)) / r; a = 10 ** ((np.median(lev)) / 20); z = band(x, r, c0 - 20, c0 + 20); y = np.real(z * np.exp(2j * np.pi * (3320 - c0) * t)) * 10 ** (3 * np.sin(2 * np.pi * t / .9) / 2 / 20); l2, _ = course(x + y, r, 3320, 20); pattern(l2, l2 > np.median(l2) - 20, "control, swinging by 3 dB every 0.9 s")
