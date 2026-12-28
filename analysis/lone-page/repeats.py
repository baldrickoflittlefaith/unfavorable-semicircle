"""Does any stretch of LONE return in it? Test B and C3 of CHECKS.txt. From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/lone-page/repeats.py WORK > analysis/lone-page/repeats.txt     (WORK: an empty folder; about ten minutes)"""
import sys, subprocess, numpy as np, scipy.fft as sf, scipy.io.wavfile as wf
from scipy.ndimage import uniform_filter1d
from scipy.signal import resample
sys.path.insert(0, "analysis/lone-page"); from measure import dec, O, R
Q = 10000; W = sys.argv[1]
def low(x): return resample(x, int(len(x) * Q / R))
def white(x, lo=200, hi=4000):   # even loudness over pitch; the tone of 1,294 Hz and its third part cut out
    n = len(x); F = sf.rfft(x); f = sf.rfftfreq(n, 1 / Q); p = uniform_filter1d(np.abs(F) ** 2, max(3, int(20 * n / Q))); G = np.where((f > lo) & (f < hi), F / np.sqrt(p + p.max() * 1e-6), 0)
    for t in (1294, 3882): G[abs(f - t) < 6] = 0
    return sf.irfft(G, n)
class Sound:
    def __init__(s, w): s.w = w; s.N = sf.next_fast_len(len(w) + 2 * Q); s.F = sf.rfft(w, s.N); s.c = np.r_[0, np.cumsum(w * w)]
    def best(s, p, lo=None, hi=None):   # best likeness, either sign, outside the places lo to hi
        q = sf.irfft(s.F * np.conj(sf.rfft(p, s.N)), s.N)[:len(s.w) - len(p) + 1]; e = s.c[len(p):] - s.c[:-len(p)]; r = np.abs(q) / np.sqrt((e[:len(q)] + .02 * s.c[-1] * len(p) / len(s.w)) * (p @ p) + 1e-12)
        if lo is not None: r[max(0, lo):max(0, hi)] = 0
        i = int(r.argmax()); return float(r[i]), i / Q
BAD = ((25.4, 27.1), (34.9, 36.5), (49.5, 51))   # short tones resemble themselves
bad = lambda t, d: any(t < b and t + d > a for a, b in BAD)
def search(w, d, step, target=None, a=0, b=75.1, speeds=(1,), rev=False):
    n = int(d * Q); S = target or Sound(w); o = []
    for t in np.arange(a, b - d, step):
        if bad(t, d): continue
        k = int(t * Q); p = w[k:k + n]; p = p[::-1] if rev else p
        for v in speeds:
            u = p if v == 1 else resample(p, int(n / v)); s, i = S.best(u, *((k - n, k + n) if target is None else ()))
            if not (target is None and bad(i, d)): o.append((s, t, i, v))
    return sorted(o)[::-1]
show = lambda o, k=4: "; ".join(f"{s:.2f} ({t:.2f} s at {i:.2f} s" + (f", speed {v:.3f}" if v != 1 else "") + ")" for s, t, i, v in o[:k])
x = dec(O + "LONE*")[:, 0]; l = low(x); w = white(l); wing = white(low(dec(O + "WINGSET*", 1, 5, 60)[:, 0]))
print("B. PIECES OF LONE IN LONE")
for d, st in ((.25, .125), (1, .5)):
    f = search(w, d, st); hs = [q for q in f if q[1] < 1.1 and abs(q[2] - q[1] - 74.0354) < .01]; r = [q for q in f if q not in hs and not (q[1] > 73.9 and abs(q[1] - q[2] - 74.0354) < .01)]
    print(f"   {d} s: the handshake's return {show(hs, 9)}\n      all others ({len(r)} pieces): {show(r)}; median {np.median([q[0] for q in r]):.2f}\n      backwards: {show(search(w, d, st, rev=True))}\n      pieces of WINGSET in LONE: {show(search(wing, d, st, Sound(w), 0, 59))}", flush=True)
SP = [2 ** (k / 12) for k in range(-12, 13) if k]
f = search(w, .25, .25, a=1.05, b=74, speeds=SP); print("   0.25 s at 24 other speeds:", show(f)); f = search(w, .25, .25, a=1.05, b=74, speeds=SP, rev=True); print("      backwards at the same speeds:", show(f), flush=True)
print("   PLANTED: 20 to 21 s laid over 60 to 61 s, overloaded, saved as Vorbis")
for g in (0, -6, -10, -15):
    y = x.copy(); c = x[20 * R:21 * R]; y[60 * R:61 * R] += c * 10 ** (g / 20); y[60 * R:61 * R] = np.clip(y[60 * R:61 * R], -.5, .5); wf.write(W + "/p.wav", R, y.astype(np.float32)); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", W + "/p.wav", "-c:a", "libvorbis", "-b:a", "80k", W + "/p.ogg"], check=True)
    v = white(low(dec(W + "/p.ogg")[:, 0])); print(f"      {g:+d} dB: 0.25 s {show(search(v, .25, .125, a=20, b=21), 7)}; 1 s {show(search(v, 1, .5, a=20, b=21.1), 1)}", flush=True)
v = l.copy(); c = l[20 * Q:21 * Q]; u = resample(c, int(Q / 1.0595)); v[60 * Q:60 * Q + len(u)] += u; print("      a semitone faster, equal loudness, 0.25 s:", show(search(white(v), .25, .125, a=20, b=21, speeds=SP), 4))
print("C3. PIECES OF 0.15 S OF THE PATCHES, 1,700 to 4,000 Hz"); z = white(l, 1700, 4000); T = z[int(9 * Q):int(11.4 * Q)]; S = Sound(T); o = []; r = []
for t in list(np.arange(9.1, 9.35, .05)) + list(np.arange(10.3, 11.06, .05)):
    k = int((t - 9) * Q); n = int(.15 * Q); p = T[k:k + n]; s, i = S.best(p, k - n, k + n); o.append((s, t, 9 + i, 1)); s, i = S.best(p[::-1]); r.append((s, t, 9 + i, 1))
print("   forwards", show(sorted(o)[::-1]), "; backwards", show(sorted(r)[::-1]))
