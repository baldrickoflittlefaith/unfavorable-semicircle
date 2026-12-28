"""check.py RECORD OTHER > check.txt : RETIO measured again for the wiki page, by code written apart from analysis/retio-rest and analysis/flash-timing (nothing imported from them).
From the project folder: OMP_NUM_THREADS=1 nice PYTHON -B analysis/retio-page/check.py RECORD OTHER   (numpy, scipy, ffmpeg)
RECORD: the sound of the public video of the record (youtube.com/watch?v=Zx_GpFDoYp4); OTHER: another band's record of the tune, as in analysis/hidden-pieces."""
import sys, glob, re, subprocess, numpy as np
from scipy.signal import butter, sosfiltfilt, stft, resample_poly
R = 44100; F = glob.glob("one-offs/second-channel/RETIO*.webm")[0]
def snd(f): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, "<f4").astype(float)
def band(x, a, b): return sosfiltfilt(butter(4, [a, b], "band", fs=R, output="sos"), x)
def picture():
    v = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", F, "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE).stdout, np.uint8).reshape(-1, 16, 16, 3).astype(float)
    j = np.r_[0, np.abs(np.diff(v, axis=0)).mean((1, 2, 3))]; c = np.flatnonzero(j > 25); d = np.diff(np.r_[0, c, len(v)])
    print("PICTURE frames", len(v), "| changes", len(c), "smallest %.1f, highest other %.1f" % (j[c].min(), np.delete(j, c).max()), "| frames a grid stays: %d to %d, middle %g; last grid %d" % (d.min(), d.max(), np.median(d), d[-1]), "| short ones (under 10 frames):", (d < 10).sum(), "next longest", sorted(d)[(d < 10).sum()])
    import os; os.path.exists("sources/web-finds/reddit/threads/4gcizc.md") or sys.exit("The Reddit thread 4gcizc is missing. To fetch it: python3 tools/get_threads.py 4gcizc")
    t = open("sources/web-finds/reddit/threads/4gcizc.md").read().split("Offset Duration")[1].split("So what does")[0]; T = [tuple(map(int, l.split())) for l in t.strip().splitlines()]; o = [a[0] for a in T][1:]; n = [a[1] for a in T if len(a) > 1]
    print("  tomasfra: changes", len(o), "durations", min(n), "to", max(n), "| not here:", {k: "%.1f" % j[k] for k in o if k not in c}, "| here, not on the list:", [k for k in c if k not in o])
    e = np.r_[0, c, len(v)]; S = np.stack([np.median(v[a:b], 0) for a, b in zip(e, e[1:])]); y = [1, 5, 8, 12, 15]; x = [1, 5, 8, 12, 15]; g = S[:, y][:, :, x]     # one pixel near the middle of each cell
    G = [r.split() for r in "G R - - B / GB B R G B / RGB - GB R GB / B G RB - RG / - - G B RG".split(" / ")]; dark = []; lit = []
    for r in range(5):
        for k in range(5):
            for q, l in enumerate("RGB"): (lit if l in G[r][k] else dark).append((round(float(np.percentile(g[:, r, k, q], 98))), "%d,%d %s" % (r + 1, k + 1, l)))
    print("  colours tomasfra gives a cell: %d, brightest value of each %d to %d | colours not given: %d, highest %s" % (len(lit), min(lit)[0], max(lit)[0], len(dark), sorted(dark)[::-1][:8]))
    m = S.mean((1, 2, 3)); i = m.argmin(); print("  darkest grid: number %d, from frame %d, average %.1f, brightest pixel %.0f; next darkest average %.1f" % (i + 1, e[i], m[i], S[i].max(), np.sort(m)[1]))
def line(a, b, name, lo=300, hi=700):
    """1-second windows of a against b: the place of the best match, and how many agree on one constant distance"""
    A, B = band(a, lo, hi), band(b, lo, hi); P = []; N = 1 << 19; w = R; M = int(1.5 * R)
    for s in range(M, len(A) - w - M, R // 2):
        if s - M < 0 or s + w + M > len(B): continue
        z = A[s:s + w]; y = B[s - M:s + w + M]; n = len(y) - w + 1; r = np.fft.irfft(np.conj(np.fft.rfft(z, N)) * np.fft.rfft(y, N), N)[:n]; e = np.r_[0, np.cumsum(y * y)]; r = r / np.sqrt((z @ z) * (e[w:] - e[:-w]) + 1e-9); i = np.abs(r).argmax(); P.append((s / R, M - i, r[i]))
    P = np.array(P); h = np.array([(np.abs(P[:, 1] - q) <= 4).sum() for q in P[:, 1]]); q = P[h.argmax(), 1]; k = np.abs(P[:, 1] - q) <= 4; print("%s: windows %d, at one distance (4 samples either way) %d = %.0f%%; chance %.2f | distance %.2f samples = %.4f s | likeness there, middle %.2f" % (name, len(P), k.sum(), 100 * k.mean(), len(P) * 9 / (2 * M), np.mean(P[k, 1]), np.mean(P[k, 1]) / R, np.median(np.abs(P[k, 2]))))
    f = np.polyfit(P[k, 0], P[k, 1], 1) if k.sum() > 5 else (0, 0); print("   drift %.2f samples over the whole sound | in each fifth: %s" % (f[0] * len(a) / R, " ".join("%.0f%%" % (100 * k[u].mean()) for u in np.array_split(np.arange(len(k)), 5)))); return int(round(np.median(P[k, 1])))
def share(a, b, d, name):
    """one steady filter from b to a, fitted on even blocks of 5 s and judged on the odd ones, and the other way round; share of the power at 100 to 700 Hz"""
    b = np.r_[np.zeros(max(d, 0)), b]; n = min(len(a), len(b)); f, t, X = stft(a[:n], R, nperseg=4096, noverlap=3072); _, _, Y = stft(b[:n], R, nperseg=4096, noverlap=3072); q = (f >= 100) & (f <= 700); X, Y = X[q], Y[q]; g = (t // 5).astype(int) % 2; E = np.zeros(X.shape)
    for s in (0, 1): u, w = g == s, g != s; H = (X[:, u] * Y[:, u].conj()).sum(1) / (np.abs(Y[:, u]) ** 2).sum(1); E[:, w] = np.abs(X[:, w] - H[:, None] * Y[:, w]) ** 2
    p = np.abs(X) ** 2; z = lambda k: 100 * (1 - E[:, k].sum() / p[:, k].sum()); print("%s: explained %.1f%% of 100 to 700 Hz | by 25 s: %s" % (name, z(t >= 0), " ".join("%.0f" % z((t >= s) & (t < s + 25)) for s in range(0, 200, 25))))
def logs(x, n=8192, hop=882, lo=50., per=48, oc=5):
    w = np.hanning(n); k = (len(x) - n) // hop; g = lo * 2 ** (np.arange(per * oc) / per) * n / R; i = g.astype(int); u = g - i; o = np.zeros((len(g), k), "f4")
    for m in range(k): s = np.abs(np.fft.rfft(x[m * hop:m * hop + n] * w)) ** 2; o[:, m] = np.log(s[i] * (1 - u) + s[i + 1] * u + 1e-4)
    from scipy.ndimage import uniform_filter1d as uf; o -= uf(o, 101, axis=1); o -= uf(o, 49, axis=0); return o / (o.std(0) + .3)
def pitches(a, b, d, name):
    """pictures of pitch (48 steps an octave) and time (50 a second): the record moved by every step from 30 semitones down to 12 up, delays -1 to 1 s, in spreads over delays of 2 to 12 s"""
    b = np.r_[np.zeros(max(d, 0)), b]; A, B = logs(a), logs(b, oc=8, lo=25.); n = min(A.shape[1], B.shape[1]); A, B = A[:, :n], B[:, :n]; A = A[48:184]; o = []      # rows of A: 100 to 710 Hz; row 0 of B is 25 Hz
    for t0, t1 in ((0, n), (0, 2500), (2500, 5000), (5000, 7500), (7500, n)):
        N = 1 << 15; FA = np.fft.rfft(A[:, t0:t1], N, axis=1); FB = np.fft.rfft(B[:, t0:t1], N, axis=1); T = []
        for s in range(-48, 121):                                  # quarter semitones lowered
            r = 96 + s + np.arange(len(A)); ok = (r >= 0) & (r < len(B)); x = np.fft.irfft((FA[ok] * FB[r[ok]].conj()).sum(0), N); far = np.r_[x[100:600], x[-600:-100]]; near = np.r_[x[-50:], x[:51]]; i = near.argmax(); T.append((s / 4, (near[i] - far.mean()) / far.std(), (i - 50) * 20))
        T = np.array(T); o.append(T); c = T.copy(); u = []
        for _ in range(4): i = c[:, 1].argmax(); u.append("%.2f down (x%.3f) %.1f spreads, %+d ms late" % (c[i, 0], 2 ** (-c[i, 0] / 12), c[i, 1], c[i, 2])); c[np.abs(c[:, 0] - c[i, 0]) < .9, 1] = -9
        print("%s, %3.0f to %3.0f s: %s" % (name, t0 / 50, t1 / 50, "; ".join(u)))
    return o
def falling(a, name, W=20):
    """stretches of W s, no record needed: the straight sloping line (in pitch) that is brightest on average, 200 to 760 Hz, slope -0.6 to +0.6 semitones a second; compared with the best of 8 pictures shuffled in time.
    W was 10 s at first: the lines were found in 6 of the 10 stretches after 100 s, and in the others a steep line through a single chord won. It was then set to 20 s, once."""
    L = logs(a); rng = np.random.default_rng(1); out = []
    for s in range(0, 200, 10):
        Z = L[:, s * 50:(s + W) * 50]; m = Z.shape[1]
        if m < 40 * W: continue
        def best(Z):
            v = []
            for q in np.arange(-.6, .601, .02): r = q * 4 * (np.arange(m) / 50 - m / 100); i = np.arange(96, 188)[:, None] + np.round(r).astype(int)[None]; k = np.where((i >= 0) & (i < len(Z)), Z[np.clip(i, 0, len(Z) - 1), np.arange(m)], 0).mean(1); v.append((k.max(), q, 50 * 2 ** ((96 + k.argmax()) / 48)))
            return max(v)
        b = best(Z); sh = max(best(Z[:, rng.permutation(m)])[0] for _ in range(8)); out.append("%d s: %+.2f st/s at %.0f Hz (%.2f; shuffled %.2f)" % (s + W / 2, b[1], b[2], b[0], sh))
    print(name, "| slope of the brightest line:\n   " + "\n   ".join(out))
if __name__ == "__main__":
    picture(); a, b, c = snd(F), snd(sys.argv[1]), snd(sys.argv[2]); print("SOUND %.3f s, record %.3f s, highest value %.3f" % (len(a) / R, len(b) / R, np.abs(a).max())); l = np.sqrt((a[:len(a) // 441 * 441].reshape(-1, 441) ** 2).mean(1)); k = np.flatnonzero(l > .02); print("  louder than 0.02 (rms in 10 ms) from %.2f to %.2f s" % (k[0] / 100, k[-1] / 100 + .01))
    f = np.fft.rfftfreq(1 << 14, 1 / R); p = np.mean([np.abs(np.fft.rfft(a[s:s + (1 << 14)] * np.hanning(1 << 14))) ** 2 for s in range(R, len(a) - (1 << 14) - R, 1 << 14)], 0); print("  power in bands:", " ".join("%d-%d Hz %.2f%%" % (x, y, 100 * p[(f >= x) & (f < y)].sum() / p.sum()) for x, y in ((0, 100), (100, 700), (700, 2200), (2200, 22050))))
    d = line(a, b, "RETIO and the record"); line(a, c, "RETIO and another band's record")
    share(a, b, d, "record"); share(a, b, d + 10 * R, "record laid 10 s wrong"); share(a, c, 0, "another band's record")
    pitches(a, b, d, "record"); pitches(a, c, 0, "another band's record")
    falling(a, "RETIO"); falling(b, "record")
