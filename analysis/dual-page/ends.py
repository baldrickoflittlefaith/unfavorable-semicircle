"""Where does the sound end in DUAL 0 to 8, and where in DUAL 9? Both channels, the last stretch.  nice PYTHON -B analysis/dual-page/ends.py > analysis/dual-page/ends.txt"""
import subprocess, glob, numpy as np
D = "archive-org/unfavorablesemicircle_201912/youtube2/"; load = lambda n, a: np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(a), "-i", glob.glob(f"{D}♐DUAL {n}-*.webm")[0], "-vn", "-ar", "44100", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, "<f4").reshape(-1, 2)
X = {n: load(n, 3900) for n in (0, 9)}
for n, x in X.items():
    k = np.flatnonzero(np.abs(x).max(1) > .001); print(f"DUAL {n}: file ends at {3900 + len(x) / 44100:.2f} s, last value over 0.001 at {3900 + k[-1] / 44100:.2f} s, left and right differ by at most {np.abs(x[:, 0] - x[:, 1]).max():.4f}")
    for a in range(3956, 3966): y = x[(a - 3900) * 44100:(a - 3899) * 44100]; print(f"   second {a}: loudness {np.sqrt((y ** 2).mean()) if len(y) else 0:.4f}", end="")
    print()
m = min(len(v) for v in X.values()); a, b = X[0][:m, 0], X[9][:m, 0]; print("shared stretch: likeness %.6f" % np.corrcoef(a, b)[0, 1])
