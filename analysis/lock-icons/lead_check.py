"""The lead's own check that LOCK's left channel is DOOM3.exe played backwards. Uses only stretches of the program that hold no picture.
Each byte is one step of the wave, 32.698 sound samples long, last byte first. No learned filter: both the sound and the bytes only lose their slow changes. For each stretch the best place in ALL of LOCK is found and compared with the place the line predicts.
nice python3 -B analysis/lock-icons/lead_check.py LOCK.f32 DOOM3.exe CONTROL.exe > analysis/lock-icons/lead_check.txt"""
import sys, numpy as np
R = 32.698; x = np.fromfile(sys.argv[1], "<f4").reshape(-1, 2); n = int(len(x) / R); c = np.concatenate([[0], np.cumsum(x[:, 0].astype(float))])
def grid(off, r=R): e = off + np.arange(n) * r; e = e[e < len(c) - 1]; return np.diff(np.interp(e, np.arange(len(c)), c))   # one value per byte
fast = lambda v: v - np.convolve(v, np.ones(9) / 9, "same")
X = [fast(grid(o)) for o in (0, 11, 22)]; rate = 48000; print("bytes that fit in LOCK", n)
for name in sys.argv[2:]:
    b = np.fromfile(name, np.uint8).astype(float); N = len(b); L = 20000; hit = tot = 0; print(name.split("/")[-1], N, "bytes"); g = np.random.default_rng(3)
    for p in range(3440000, N - L, 60000):
        s = fast(b[p:p + L][::-1]); s = (s - s.mean()) / s.std() if s.std() > 0 else s; best = (0, 0)
        for o, v in zip((0, 11, 22), X):
            m = 2 ** 22; q = np.fft.irfft(np.fft.rfft(v, m) * np.conj(np.fft.rfft(s, m)), m)[:len(v) - L]; k = np.concatenate([[0], np.cumsum(v ** 2)]); w = np.sqrt(np.maximum(k[L:L + len(q)] - k[:len(q)], 1e-9) * L); q = q / w; i = int(np.abs(q).argmax())
            if abs(q[i]) > abs(best[0]): best = (q[i], (i * R + o) / rate)
        want = 2.64 + (N - p - L) * R / rate; ok = abs(best[1] - want) < 1; hit += ok; tot += 1; print("bytes %d on: best %.3f at %.1f s, predicted %.1f s %s" % (p, best[0], best[1], want, "MATCH" if ok else ""))
    print("matches", hit, "of", tot)
