"""Test 7 of CHECKS.txt: what does RATE play after its first 200 seconds?   usage: PY -B rate16.py > rate16.txt"""
import glob, os, subprocess; os.environ["OMP_NUM_THREADS"] = "1"; import numpy as np; from scipy import signal, fft
R = os.path.dirname(os.path.abspath(__file__)) + "/../../"; SR = 11025
def dec(f, sr=SR): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-ar", str(sr), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE).stdout, "<f4").reshape(-1, 2).astype(float)
A = dec(R + "one-offs/stabilitory-newing/RATE.webm"); M = dec(R + "one-offs/stabilitory-newing/RATE.mp4"); f16 = [f for f in glob.glob(R + "stabilitory-newing-BROTHER/*BROTHER 16-*")][0]; B = dec(f16); print("seconds: RATE WebM %.2f, MP4 %.2f, BROTHER 16 %.2f" % tuple(len(x) / SR for x in (A, M, B)))
lev = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
print("level by 20 s, left and right, decibels:", *[f"{t}:{lev(A[t * SR:(t + 20) * SR, 0]):.0f}/{lev(A[t * SR:(t + 20) * SR, 1]):.0f}" for t in range(0, len(A) // SR, 20)])
def slow(x, f): n = int(len(x) * f); p = np.arange(n) / f; return np.interp(p, np.arange(len(x)), x)
def ncc(sig, t):
    n = len(t); t = t - t.mean(); N = fft.next_fast_len(len(sig) + n); c = fft.irfft(fft.rfft(sig, N) * np.conj(fft.rfft(t, N)), N)[:len(sig) - n + 1]; a = np.r_[0, np.cumsum(sig)]; b = np.r_[0, np.cumsum(sig ** 2)]; v = b[n:] - b[:-n] - (a[n:] - a[:-n]) ** 2 / n; return c / np.sqrt(np.maximum(v, 1e-6 * n) * (t @ t) + 1e-12)
hp = signal.butter(4, 150, "high", fs=SR, output="sos"); a = signal.sosfiltfilt(hp, A[:, 0]); L = int(.45 * SR)
for lab, x in (("slowed 1.132", slow(B[:, 0], 1.132)), ("slowed 1.132, backwards", slow(B[:, 0], 1.132)[::-1]), ("slowed 1.10 (control)", slow(B[:, 0], 1.10))):
    x = signal.sosfiltfilt(hp, x); q = []
    for t in np.arange(0, len(a) / SR - .5, 2.5): p = a[int(t * SR):int(t * SR) + L]; q.append((t, float(ncc(x, p).max()) if np.sqrt((p ** 2).mean()) > 1e-4 else np.nan))
    q = np.array(q); print(f"BROTHER 16 {lab}: share of pieces with a likeness of 0.5 or more, by 25 s:", *[f"{int(t)}:{np.nanmean(q[(q[:, 0] >= t) & (q[:, 0] < t + 25), 1] >= .5):.2f}" for t in range(0, int(q[-1, 0]), 25)])
def repeats(x, lo=.2, hi=30.):
    x = x - x.mean(); N = fft.next_fast_len(2 * len(x)); c = fft.irfft(np.abs(fft.rfft(x, N)) ** 2, N)[:len(x)]; e = np.r_[0, np.cumsum(x ** 2)]; k = np.arange(int(lo * SR), int(min(hi, len(x) / SR * .7) * SR)); v = c[k] / np.sqrt((e[-1] - e[k]) * (e[len(x) - k]) + 1e-12); o = []
    for _ in range(3): i = int(v.argmax()); o.append((round(float(k[i] / SR), 4), round(float(v[i]), 2))); v[max(0, i - 300):i + 300] = -1
    return o
for ch, s in ((0, "left"), (1, "right")):
    print("best repeats,", s, "(seconds, likeness), by 40 s:"); [print(f"   {t}-{t + 40}", *repeats(A[t * SR:(t + 40) * SR, ch])) for t in range(0, len(A) // SR - 40, 40)]
for t0, t1 in ((202, 227), (227, 252), (202, 252)):
    for ch in (0, 1): print(f"{t0}-{t1} s, side {'LR'[ch]}: best repeats", *repeats(A[t0 * SR:t1 * SR, ch], .2, 15), "| next to multiples of 1.00267:", *[round(max(repeats(A[t0 * SR:t1 * SR, ch], k * 1.00267 - .004, k * 1.00267 + .004)[0][1:]), 2) for k in range(1, 9)])
def half(x): x = x - np.median(x); p, n = (x[x > 0] ** 2).sum(), (x[x < 0] ** 2).sum(); return max(p, n) / (p + n)
print("share of energy on the larger side of the middle value, by 10 s, left/right:", *[f"{t}:{half(A[t * SR:(t + 10) * SR, 0]):.2f}/{half(A[t * SR:(t + 10) * SR, 1]):.2f}" for t in range(0, len(A) // SR - 10, 10)])
