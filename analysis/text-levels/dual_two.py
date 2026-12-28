"""dual_two.py FILE...: DUAL's noise by bands of pitch: after how long does each band return? Likeness of 45 to 75 s with itself later, one side only."""
import sys, subprocess, numpy as np
from scipy.signal import butter, sosfiltfilt
for f in sys.argv[1:]:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", f, "-t", "130", "-vn", "-af", "pan=mono|c0=c0", "-ar", "44100", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, "<f4").astype(float); print(f.split("/")[-1])
    for lo, hi in ((.5, 8.4), (8.4, 17.6), (17.6, 40), (40, 47), (47, 200), (200, 1000), (1000, 2400)):
        y = sosfiltfilt(butter(3, (lo, hi), "band", fs=44100, output="sos"), x); a, b = 45*44100, 75*44100; s = y[a:b]
        def best(c, w, st):
            L = np.arange(int((c-w)*44.1), int((c+w)*44.1), st); r = [s@y[a+l:b+l]/np.sqrt((s@s)*(y[a+l:b+l]@y[a+l:b+l])) for l in L]; i = int(np.argmax(r)); return L[i]/44.1, r[i]
        o = []
        for k in (1, 5): st = max(1, int(44100/hi/40)); c, r = best(1192*k, 12, st); c, r = best(c, .3, 1); o.append("after %d: %.3f ms (%.4f), at 1190.55: %.4f, at 1193.60: %.4f" % (k, c/k, r, best(1190.55*k, .02, 1)[1], best(1193.6*k, .02, 1)[1]))
        print("  %6.1f to %6.1f Hz, height %.4f | %s" % (lo, hi, s.std(), " | ".join(o)), flush=True)
