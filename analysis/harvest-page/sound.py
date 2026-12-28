"""python sound.py WORK : check D of CHECKS.txt. Run in the project folder. WORK: a folder with 300 MB free.
The soundtrack is read once as a stream and kept on disk at 2,205 points a second, and as one value for each 70.56 samples. It is never held whole in memory."""
import subprocess, glob, sys, os, numpy as np; from scipy.fft import rfft, irfft, next_fast_len; from scipy.signal import resample
W = sys.argv[1] + "/"; R = 2205; V = glob.glob("one-offs/second-channel/*HARVEST-*.webm")[0]; hm = lambda t: "%d:%02d:%05.2f" % (t // 3600, t % 3600 // 60, t % 60)
if not os.path.exists(W + "v.f4"):
    subprocess.run(["nice", "ffmpeg", "-nostdin", "-v", "error", "-y", "-i", V, "-map", "0:a:0", "-ar", str(R), "-f", "s16le", W + "x.s16"], check=True)
    p = subprocess.Popen(["nice", "ffmpeg", "-nostdin", "-v", "error", "-i", V, "-map", "0:a:0", "-f", "f32le", "-"], stdout=subprocess.PIPE); o = open(W + "v.f4", "wb"); n = 0; k = 0; rms = []; top = 0; left = np.zeros(0, "f4")
    while b := p.stdout.read(4 * 44100 * 40):
        a = np.frombuffer(b, "<f4"); s = a[:len(a) // 44100 * 44100].reshape(-1, 44100); rms += np.sqrt((s.astype(float) ** 2).mean(1)).tolist(); u = np.flatnonzero(np.abs(a) > .001); top = n + u[-1] if len(u) else top
        y = np.r_[left, a]; at = n - len(left); m = int((n + len(a)) / 70.56); e = np.round(np.arange(k, m + 1) * 70.56).astype(int) - at; (np.add.reduceat(y[:e[-1]], e[:-1]) / np.diff(e)).astype("<f4").tofile(o); left = y[e[-1]:]; k = m; n += len(a)
    o.close(); np.save(W + "rms.npy", rms); print("samples", n, "seconds %.2f" % (n / 44100), "| last sample over -60 dB at", hm(top / 44100))
x = np.memmap(W + "x.s16", "<i2", "r"); v = np.memmap(W + "v.f4", "<f4", "r"); rms = np.load(W + "rms.npy")
def white(a, r, lo=40, hi=950):
    n = next_fast_len(len(a)); X = rfft(a.astype(float), n); f = np.arange(len(X)) * r / n; h = max(2, int(5 * n / r)); c = np.cumsum(np.r_[0, np.abs(X) ** 2]); i = np.arange(len(X)); X /= np.sqrt((c[np.minimum(i + h, len(X))] - c[np.maximum(i - h, 0)]) / (2 * h)) + 1e-9; X[(f < lo) | (f > hi)] = 0; return irfft(X, n)[:len(a)]
def ncc(y, q):
    n = next_fast_len(len(y) + len(q)); q = q / np.linalg.norm(q); c = np.cumsum(np.r_[0, y ** 2]); e = np.sqrt(np.maximum(c[len(q):] - c[:-len(q)], 1e-3 * c[-1] / len(y) * len(q))); return irfft(rfft(y, n) * rfft(q, n).conj(), n)[:len(e)] / e
cut = lambda t, d: x[int(round(t * R)):int(round((t + d) * R))]
def places(t0, d, mark):
    """every place in HARVEST that holds the raw passage t0 .. t0 + d; 400 s at a time; also the best score of the passage backwards"""
    q = white(cut(t0 - 1, d + 2), R)[R:-R]; o = []; bad = 0
    for a in range(0, 35000, 400):
        y = cut(a, 400 + d)
        if len(y) < 2 * len(q) or np.abs(y).max() < 30: continue
        y = white(y, R); s = ncc(y, q); bad = max(bad, np.abs(ncc(y, q[::-1])).max())
        while True:
            k = int(np.abs(s).argmax())
            if abs(s[k]) < mark: break
            if k < 400 * R: o.append((a + k / R, float(s[k])))
            s[max(0, k - R):k + R] = 0
    return sorted(o), bad
# the long recording: its second 4 to 14, from one raw play; then followed second by second against that play
L0 = 7173.113; got, bad = places(L0 + 4, 5, .3); st = [t - 4 for t, _ in got]; print("\nLONG: %d places, lowest score %.2f, best backwards %.2f" % (len(got), min(s for _, s in got), bad)); ends = []
for t, s in zip(st, [s for _, s in got]):
    n = 4; miss = 0; last = 4
    while miss < 4 and n < 552:
        a = white(cut(t + n - .5, 2), R); b = white(cut(L0 + n - .5, 2), R); c = irfft(rfft(a, 2 * len(a)) * rfft(b, 2 * len(a)).conj(), 2 * len(a)); c = np.abs(np.r_[c[-20:], c[:20]]).max() / np.linalg.norm(a) / np.linalg.norm(b); miss = 0 if c > .25 else miss + 1; last = n + 1.5 if c > .25 else last; n += 1
    ends.append(last); print("  starts %s  first sound %s  stops after %.0f s of the recording  score %.2f" % (hm(t), hm(t + 2.89), last, s))
h = len(st) // 2; print("second series minus first:", np.round([b - a for a, b in zip(st[:h], st[h:])], 3)); on = np.zeros(len(rms), bool)
for t, e in zip(st, ends): on[int(t + 3):int(t + e)] = True
live = rms > .001; print("loudness, middle of the seconds: in the plays %.1f dB, elsewhere %.1f dB | seconds in the plays %d of %d with sound" % (20 * np.log10(np.median(rms[on & live])), 20 * np.log10(np.median(rms[~on & live])), on.sum(), live.sum()))
loud = rms > 10 ** (-9 / 20); print("seconds over -9 dB: %d, of them in the plays %.1f%%" % (loud.sum(), 100 * on[loud].mean()))
for nm, t0, offs in (("FIRST TONE", 10368.906, (30, 120, 160)), ("SECOND TONE", 21261.871, (90, 140)), ("SECOND TONE, its beginning", 8091.0, (20,))):
    for o in offs: g, bad = places(t0 + o, 10, .25); print(nm, "second %d to %d: %d places, scores %.2f to %.2f, best backwards %.2f |" % (o, o + 10, len(g), min(s for _, s in g), max(s for _, s in g), bad), " ".join(hm(t - o)[:-3] for t, _ in g))
# REDLOC
r = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", glob.glob("one-offs/second-channel/*REDLOC-*.webm")[0], "-map", "0:a:0", "-ac", "1", "-ar", "8820", "-f", "f32le", "-"], capture_output=True).stdout, "<f4")
for q in (2.0503, 2.04, 2.06, 2.0):
    y = white(resample(r, int(len(r) * q * R / 8820)), R); k = []; back = 0
    for a in range(5, 530, 20): p = white(cut(L0 + a, 20), R); c = ncc(y, p); i = int(np.abs(c).argmax()); k.append((i / R - a, abs(c[i]))); back = max(back, np.abs(ncc(y, p[::-1])).max())
    sh = np.array(k); g = max((np.abs(sh[:, 0] - s) < .1).sum() for s in sh[:, 0]); s0 = max(sh[:, 0], key=lambda s: (np.abs(sh[:, 0] - s) < .1).sum()); print("REDLOC slowed %.4f times: %d of %d pieces of 20 s within 0.1 s of one line (%.2f s), their middle score %.3f, best backwards %.3f" % (q, g, len(k), s0, np.median(sh[np.abs(sh[:, 0] - s0) < .1, 1]), back))
# the slowed layer: v read at 44,100 a second is HARVEST 70.56 times as fast
z = resample(np.array(v[:len(v) // 20 * 20]), len(v) // 20); y = white(z, 2205); print("HARVEST 70.56 times as fast lasts %.2f s" % (len(z) / 2205))
for nm, t0, end in (("first tone recording", 10368.906, 174), ("second, from its 71st second", 21261.871 + 71, 101), ("second, its first 60 s", 8091.0, 60)):
    k = []; back = 0
    for a in range(0, end - 9, 10): p = white(cut(t0 + a, 10), R); c = ncc(y, p); i = int(np.abs(c).argmax()); k.append((a, i / R - a, c[i])); back = max(back, np.abs(ncc(y, p[::-1])).max())
    s0 = max(k, key=lambda q: sum(abs(q[1] - w[1]) < .01 for w in k))[1]; g = [w for w in k if abs(w[1] - s0) < .01]; print("%s: %d of %d pieces of 10 s within 0.01 s of one line, middle score %.2f, best backwards %.2f; pieces from %d to %d s; HARVEST second %.0f slowed = the play's start; last matched piece ends at %s" % (nm, len(g), len(k), np.median([w[2] for w in g]), back, g[0][0], g[-1][0] + 10, s0 * 70.56, hm((g[-1][0] + 10 + s0) * 70.56)))
