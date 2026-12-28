"""rails.py WAVDIR : how much of each sound lies at a limit, per channel and copy"""
import sys, glob, os, numpy as np
from scipy.io import wavfile
import warnings; warnings.filterwarnings("ignore")
print("%-12s ch  rate    max    p99.9  low-limit   share  pile | high  share  pile | silent" % "sound")
for f in sorted(glob.glob(sys.argv[1] + "/*.wav")):
    try: r, x = wavfile.read(f, mmap=True)
    except Exception as e: print(os.path.basename(f), "unreadable", type(e).__name__); continue
    x = x.reshape(len(x), -1)
    for c in range(min(2, x.shape[1])):
        n = len(x); y = np.asarray(x[:, c][:min(n, 40_000_000)], float); y = y[::max(1, len(y) // 8_000_000)] if len(y) > 8_000_000 else y
        out = []
        for s in (-1, 1):
            z = s * y; h, e = np.histogram(z, np.arange(0, 1.6, .01)); k = np.argmax(np.where(e[:-1] > .3 * z.max(), h, 0)); lim = e[k] + .005
            hi = np.mean(z > lim - .03); below = np.mean((z > lim - .09) & (z <= lim - .06)) + 1e-9; peak = np.mean(abs(z - lim) < .015); out += [s * lim, 100 * hi, peak / below]
        print("%-12s %d %6d %7.3f %7.3f %7.3f %7.2f%% %6.1f | %6.3f %6.2f%% %6.1f | %.1f%%" % (os.path.basename(f)[:-4], c, r, abs(y).max(), np.percentile(abs(y), 99.9), *out, 100 * np.mean(abs(y) < 1e-4)))
