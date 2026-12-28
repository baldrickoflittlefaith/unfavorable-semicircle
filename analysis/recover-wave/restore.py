"""Part 1, test R1 of CHECKS.txt: the wave of RECOVER's tones, averaged over its turns.   python -B restore.py WEBM MP4 > restore.txt    writes wave.tsv (overtones) and turn.tsv (110 heights)"""
import sys, subprocess, pathlib, numpy as np
D = pathlib.Path(__file__).parent; np.set_printoptions(legacy="1.25", linewidth=200)
def sound(p): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", p, "-map", "0:a:0", "-ar", "44100", "-f", "f32le", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout, "<f4").reshape(-1, 2).astype(float)
def turns(x, P):                                   # x one channel, stretch of a tone -> mean turn, error of the mean, number of turns
    n = len(x) // P; q = x[:n * P].reshape(n, P); q = q - q.mean(1, keepdims=True); return q.mean(0), q.std(0) / n ** .5, n
def align(a, b, K):                                # shift (part of a turn) that lays b on a, overtones 1..K
    k = np.arange(1, K + 1); g = np.arange(20000) / 20000; r = np.real(np.exp(-2j * np.pi * np.outer(g, k)) @ (np.conj(a[k]) * b[k])); j = r.argmax()
    return g[j], r[j] / np.sqrt((abs(a[k]) ** 2).sum() * (abs(b[k]) ** 2).sum())
F = {}
for c, p in (("webm", sys.argv[1]), ("mp4", sys.argv[2])):
    y = sound(p); R = np.abs(y[:, 1]); print("==", c, y.shape)
    for t, P, lo, hi in ((1, 110, 0, 2.5), (2, 54, 4.5, 6.9)):
        a, b = int(lo * 44100), min(int(hi * 44100), len(y)); q = np.flatnonzero(R[a:b] > .05 * R[a:b].max()); i, j = a + q[0] + 882, a + q[-1] - 882
        m, e, n = turns(y[i:j, 1], P); F[c, t] = np.fft.rfft(m) / P * 2; M, _, _ = turns(y[i:j, 0], P); o = [np.std(turns(y[i:j, 0], Q)[0]) for Q in range(P - 13, P + 14) if abs(Q - P) > 3]
        print("tone", t, "samples %d to %d, %d turns | swing %.4f, mean %.4f | error of the mean over the turns %.5f = %.3f of 256 steps" % (i, j, n, np.std(m), y[i:j, 1].mean(), e.mean(), e.mean() * 128), "| left channel at this period %.6f, at 20 others %.6f to %.6f" % (np.std(M), min(o), max(o)))
        S = np.fft.rfft(y[i:j, 0] * np.hanning(j - i)); print("   overtones over 1/300 of the strongest: up to", max(np.flatnonzero(abs(F[c, t]) > abs(F[c, t]).max() / 300)))
sh = lambda f, s: f * np.exp(-2j * np.pi * s * np.arange(len(f)))
def lay(a, b, K): s, r = align(a, b, K); return sh(b, s), s, r
out = {}
for t, K in ((1, 48), (2, 18)):
    b, s, r = lay(F["webm", t], F["mp4", t], K); m = (F["webm", t] + b) / 2; e = abs(F["webm", t] - b) / 2 ** .5; out[t] = m, e
    k = np.arange(1, K + 1); print("tone", t, "copies: shift %.4f turns, likeness %.6f, difference %.1f dB under the wave (overtones 1 to %d)" % (s, r, 10 * np.log10((e[k] ** 2).sum() / (abs(m[k]) ** 2).sum()), K))
m1, e1 = out[1]; b2, s, r = lay(m1, out[2][0], 18); g = np.real(np.vdot(b2[1:19], m1[1:19])) / (abs(b2[1:19]) ** 2).sum(); b2 = b2 * g
print("tone 2 on tone 1: likeness over 18 overtones %.4f, strength 1/%.3f" % (r, g)); T = np.fft.irfft(m1, 110) * 110 / 2; E = np.fft.irfft(np.r_[m1[:49] * 0 + (F["webm", 1][:49] - lay(F["webm", 1], F["mp4", 1], 48)[0][:49]), np.zeros(7)], 110) * 55 / 2 ** .5
print("error of a height from the two copies: %.5f = %.2f of 256 steps of full scale, largest %.2f" % (E.std(), E.std() * 128, abs(E).max() * 128))
print("overtone, dB, phase (parts of a turn), error dB, | tone 2: dB, phase difference in degrees"); w = open(D / "wave.tsv", "w"); w.write("overtone\tstrength\tphase_rad\terror\n")
top = abs(m1).max()
for k in range(1, 55):
    w.write("%d\t%.6f\t%.4f\t%.6f\n" % (k, abs(m1[k]) / top, np.angle(m1[k]), e1[k] / top))
    d = "%6.1f %6.0f" % (20 * np.log10(abs(b2[k]) / top), np.degrees(np.angle(b2[k] / m1[k]))) if k < 24 else ""
    print("%3d %6.1f %6.3f %6.1f | %s" % (k, 20 * np.log10(abs(m1[k]) / top + 1e-9), np.angle(m1[k]) / 2 / np.pi, 20 * np.log10(e1[k] / top + 1e-9), d))
np.savetxt(D / "turn.tsv", np.c_[T, E], fmt="%.5f", delimiter="\t", header="height (1 = full scale)\terror", comments="")
with open(D / "wave2.tsv", "w") as w:                    # tone 2, laid on tone 1, overtones 1 to 18
    w.write("overtone\tstrength\tphase_rad\terror\n"); [w.write("%d\t%.6f\t%.4f\t%.6f\n" % (k, abs(b2[k]) / top, np.angle(b2[k]), e1[k] / top)) for k in range(1, 19)]
