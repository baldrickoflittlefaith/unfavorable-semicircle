"""tempo.py FOLDER_OF_MP4S SCRATCH : is there a beat of 17,536.95 samples in BELT 5? See CHECKS.txt, step 1."""
import sys, os, subprocess, numpy as np
from scipy.signal import butter, sosfiltfilt, fftconvolve
SR = 44100; P0 = 17536.95
def load(n):
    f = os.path.join(sys.argv[2], "belt%d.npy" % n)
    if not os.path.exists(f):
        b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", os.path.join(sys.argv[1], "⊕BELT %d.mp4" % n), "-f", "f32le", "-c:a", "pcm_f32le", "-"], capture_output=True).stdout
        np.save(f, np.frombuffer(b, "f4").reshape(-1, 2))
    return np.load(f, mmap_mode="r")
def lay(p, w):                                       # likeness of piece p at every place of w
    p = p - p.mean(); n = len(p); c = fftconvolve(w, p[::-1], "valid"); s = np.concatenate([[0], np.cumsum(w)]); q = np.concatenate([[0], np.cumsum(w * w)])
    v = (q[n:] - q[:-n]) - (s[n:] - s[:-n]) ** 2 / n
    return c / np.sqrt(np.maximum(v, 1e-6 * v.max() + 1e-12) * (p @ p) + 1e-12)
def distances(x):
    out = []
    for a in range(0, len(x) - 22 * SR, int(1.5 * SR)):
        p = x[a:a + SR]
        if p.std() < 1e-3: continue
        w = x[a + 4000:a + 21 * SR]; f = lay(p, w); lim = max(.6, lay(p[::-1], w).max() + .1); g = f.copy()
        while True:
            i = int(g.argmax())
            if g[i] <= lim: break
            if 0 < i < len(f) - 1: l, m, r = f[i - 1:i + 2]; d = .5 * (l - r) / (l - 2 * m + r)
            else: d = 0
            out.append((i + 4000 + d, float(f[i]), a / SR)); g[max(0, i - 2000):i + 2000] = -1
    out.sort(); groups = []
    for d in out:
        if groups and d[0] - groups[-1][-1][0] < 5: groups[-1].append(d)
        else: groups.append([d])
    return groups
def onset(x):
    h = sosfiltfilt(butter(4, 1000, "high", fs=SR, output="sos"), x); n = len(h) // 64; e = np.log((h[:n * 64].reshape(n, 64) ** 2).mean(1) + 1e-7)
    return np.maximum(0, np.diff(e, prepend=e[0]))
def wrap(o, beats): t = np.arange(len(o)) * 64.; return np.array([abs((o * np.exp(-2j * np.pi * t / b)).sum()) / o.sum() for b in beats])
def simple(b): return any(abs(b * q / p / P0 - 1) < .002 for p in range(1, 7) for q in range(1, 7) if 1 / 3 <= p / q <= 3)
for n in (5, 1, 0, 14, 16, 20):
    x = np.asarray(load(n)[:, 0], "f8"); print("BELT", n, "seconds %.2f" % (len(x) / SR))
    g = distances(sosfiltfilt(butter(4, 300, "high", fs=SR, output="sos"), x)); D = np.array([np.median([k[0] for k in q]) for q in g]); L = [max(k[1] for k in q) for q in g]
    if len(D):
        r = D / P0; on = abs(r - r.round()) * P0 <= 5
        print("  different distances", len(D), "| whole numbers of mnat's beat", int(on.sum()), "|", " ".join("%d(%.2f, x%d, %.2f)" % (round(a), (a - round(a)) * P0, len(q), l) for a, o, q, l in zip(r, on, g, L) if o))
        print("  others, in beats:", " ".join("%.3f" % a for a, o in zip(r, on) if not o)[:400])
        B = np.arange(12000, 40000, .25); c = np.zeros(len(B), int)
        for d in D: q = d / B; c += abs(q - q.round()) * B <= 5
        k = np.argsort(-c, kind="stable"); print("  best beats:", [(float(B[i]), int(c[i]), bool(simple(B[i]))) for i in k[:6]], "| best that is not related:", next((float(B[i]), int(c[i])) for i in k if not simple(B[i])))
    o = onset(x); h = len(o) // 2
    for lab, q in (("first half", o[:h]), ("second half", o[h:])):
        B = 1 / np.arange(1 / 40000, 1 / 12000, 1 / (len(q) * 64) / 4); w = wrap(q, B); k = []
        for i in np.argsort(-w):
            if all(abs(B[i] / B[j] - 1) > .003 for j in k): k.append(i)
            if len(k) == 4: break
        print("  onsets,", lab, "| mnat's beat %.3f" % wrap(q, [P0])[0], "| highest", [(round(float(B[i]), 1), round(float(w[i]), 3), round(float(B[i] / P0), 3)) for i in k])
