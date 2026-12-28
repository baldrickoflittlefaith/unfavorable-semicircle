"""Follow-ups of tests 1 and 2.   PY -B followup17.py FOLDER > followup17.txt   (FOLDER with rest.npy of maxtend.py)"""
import sys; from common17 import *
from scipy.signal import butter, sosfiltfilt
R = 16000; S = seasons(); K = [f for f, _ in S["12"].values()]; so = butter(4, [200, 3000], "bandpass", fs=R, output="sos"); X = [sosfiltfilt(so, dec(D + f)) for f in K]
def like(a, b):
    N = 1 << int(np.ceil(np.log2(len(a) + len(b)))); c = np.fft.irfft(np.fft.rfft(b, N) * np.conj(np.fft.rfft(a, N)), N); ca, cb = np.r_[0, np.cumsum(a ** 2)], np.r_[0, np.cumsum(b ** 2)]; s = np.arange(-(len(a) - R), len(b) - R + 1); i0, i1 = np.maximum(0, -s), np.minimum(len(a), len(b) - s); q = np.abs(c[s % N]) / np.sqrt((ca[i1] - ca[i0]) * (cb[i1 + s] - cb[i0 + s]) + 1e-12 * ca[-1] * cb[-1] + 1e-20)
    k = int(q.argmax()); return float(q[k]), s[k] / R, (i1[k] - i0[k]) / R
n = len(X); real = sorted(((*like(X[i], X[j]), K[i][-15:-4], K[j][-15:-4]) for i in range(n) for j in range(i)), reverse=True); back = max(like(X[i][::-1], X[j])[0] for i in range(n) for j in range(i))
print(f"PAIRS OF KNOCK SOUNDS: {len(real)}, highest with one backwards {back:.3f}; over 0.9: {sum(r[0] > .9 for r in real)}; between: {sum(back < r[0] <= .9 for r in real)}")
for r in real[:14]: print("   likeness %.3f, second begins %.4f s from the first, common %.2f s, %s %s" % r)
T = bank(S); E = np.load(sys.argv[1] + "/rest.npy").astype(float); md = collections.defaultdict(list)
for s in ("03", "05", "07", "11", "13", "14"):
    for f, t in S[s].values():
        if t in "HF" and len(t) == 1 and len(md[t]) < 6: md[t].append(f)
def trim(x): e = np.convolve(x ** 2, np.ones(800) / 800, "same"); i = np.flatnonzero(e > e.max() * .003); return x[i[0]:i[-1] + 1]
for c, a in (("H", 1060), ("F", 280)):
    e = E[a * R:(a + 20) * R]; M = Matched(e, R, 200, 1600); ref = T[c]; print(c, "at", a, "to", a + 20, "s:")
    for f in md[c]:
        x = trim(dec(D + f)); L = 1 << 17; off = np.fft.irfft(np.fft.rfft(x, L) * np.conj(np.fft.rfft(ref, L)), L); o = int(off.argmax()); o = o - L if o > L // 2 else o; q, k = M.score(x); print("   clip %s: score %.3f at %.4f s (moment of the first clip's beginning: %.4f)" % (f[-15:-4], q, a + k / R, a + (k + o) / R))
