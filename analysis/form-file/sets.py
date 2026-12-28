"""List the runs of FORM 2 that repeat with a frame length of 2^k samples.  python3 -B sets.py FORM2.npy     Rule in CHECKS.txt: 64-sample means, windows of 8,192 samples, r 0.35 or more with the stretch one frame earlier, median over 5 windows."""
import sys, numpy as np
x = np.load(sys.argv[1], mmap_mode="r")[0]; m = len(x) // 64; v = np.concatenate([np.asarray(x[i:i + 64 * 65536], float).reshape(-1, 64).mean(1) for i in range(0, m * 64 - 64 * 65536, 64 * 65536)]); B = 128; n = len(v) // B
def z(u): u = u.reshape(-1, B); u = u - u.mean(1, keepdims=True); return u / (np.sqrt((u * u).sum(1, keepdims=True)) + 1e-9)
Z = z(v[:n * B])
for L in (8192, 16384, 32768, 65536, 131072, 262144, 524288):
    k = L // 64 // B; r = (Z[k:] * Z[:-k]).sum(1); r = np.array([np.median(r[max(0, i - 2):i + 3]) for i in range(len(r))]); on = r >= .35; o = []; i = 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j]: j += 1
            if j - i >= max(k, 6): a, b = i * 8192, (j + k) * 8192; o.append("%.1f-%.1f s = %.1f frames (r %.2f)" % (a / 44100, b / 44100, (b - a) / L, np.mean(r[i:j])))
            i = j
        i += 1
    print("frame of %6d samples:" % L, "; ".join(o))
