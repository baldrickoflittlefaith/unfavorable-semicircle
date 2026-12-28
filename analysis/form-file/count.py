"""How many pictures at each size?  python3 -B count.py FORM2.npy     Eight pictures inside a set are averaged; that mean is then laid over every step of one frame before and after, in halves of a frame, on 16-sample means."""
import sys, numpy as np
x = np.load(sys.argv[1], mmap_mode="r")[0]
for nm, L, t in (("A", 16384, 187), ("A", 65536, 210), ("A", 262144, 300), ("C", 8192, 636), ("C", 32768, 655), ("C", 131072, 720), ("D", 8192, 837), ("D", 32768, 855), ("D", 131072, 882)):
    k = 8 if L < 262144 else 6; k = 4 if (nm, L) == ("D", 131072) else k; s = t * 44100 // 16 * 16; m = lambda a: np.asarray(x[a:a + L // 2], float).reshape(-1, 16).mean(1); H = L // 2
    T = [sum(m(s + i * L + h * H) for i in range(k)) for h in (0, 1)]; out = {}; j = -400
    for j in range(-400, 401):
        a = s + j * H
        if a < 0 or a + H > len(x): continue
        out[j] = np.corrcoef(m(a), T[j % 2])[0, 1]
    lo = 0; hi = 0
    while lo - 1 in out and max(out[lo - 1], out.get(lo - 2, 0)) > .3: lo -= 1
    while hi + 1 in out and max(out[hi + 1], out.get(hi + 2, 0)) > .3: hi += 1
    print("set %s, frame of %6d samples: from %.2f to %.2f s, %.1f frames (typical r %.2f; just outside %.2f and %.2f)" % (nm, L, (s + lo * H) / 44100, (s + (hi + 1) * H) / 44100, (hi + 1 - lo) / 2, np.median([out[i] for i in range(lo, hi + 1)]), out.get(lo - 1, np.nan), out.get(hi + 1, np.nan)))
