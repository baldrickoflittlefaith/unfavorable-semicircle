"""noise_line.py : as noise.py, with a straight line (error against character number) taken out of each list of errors"""
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): from noise import *
for n in (2, 3):
    R = {k: (lambda d: d - np.polyval(np.polyfit(t[w], d, 1), t[w]))(E[n, k][w]) for k in ("webm", "mp4", "rar")}
    for b in ("mp4", "rar"): print("CLEAN %d, line taken out, %d characters: webm with %s correlation %.2f; RMS %.2f and %.2f" % (n, w.sum(), b, np.corrcoef(R["webm"], R[b])[0, 1], R["webm"].std(), R[b].std()))
