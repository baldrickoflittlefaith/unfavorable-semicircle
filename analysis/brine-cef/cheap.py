"""cheap.py MP4FOLDER FILE...: the cheap test of a candidate. Ten seconds of raw sound of BRINE 5, 6 and 8, no learned filter, laid on every place of each whole file, forwards and backwards.
Measure of brine-rows/lead_check.py (written apart from the byte decoder). Files are read as bytes only. Prints one line a file."""
import sys, glob, subprocess, numpy as np
from scipy.signal import oaconvolve
from scipy.ndimage import uniform_filter1d
N = 50000; hp = lambda x: x-uniform_filter1d(x, 41); S = []
for k, t in ((5, 100), (6, 60), (8, 60)):
    f = sorted(glob.glob(f"{sys.argv[1]}/*BRINE {k}-*.mp4")+glob.glob(f"{sys.argv[1]}/*BRINE {k}.mp4"))[0]
    a = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t), "-t", "11", "-i", f, "-ac", "2", "-ar", "40000", "-f", "f32le", "-"], capture_output=True).stdout, "f4").reshape(-1, 2)
    S.append((k, a[:, 0]-.594*a[:, 1]))
def best(F, Z, x):
    x = hp(x); r = oaconvolve(F, x[::-1], "valid")/(Z*np.linalg.norm(x)); i = int(r.argmax()); v = r[i]; r[max(0, i-300):i+300] = 0; return float(v), i, float(r.max())
for p in sys.argv[2:]:
    F = hp(np.fromfile(p, "u1").astype("f4")); c = np.r_[0, np.cumsum(F.astype("f8")**2)]; Z = np.sqrt(np.maximum(c[N:]-c[:-N], N)).astype("f4"); out = []; ok = 0
    for k, a in S:
        X = [np.convolve(a, np.ones(4)/4, "same")[h::8][:N].astype("f4") for h in (0, 2, 4, 6)]
        b = max(best(F, Z, x) for x in X); w = max(best(F, Z, x[::-1])[0] for x in X); ok += b[0] >= .85 and b[2] < b[0]/2 and w <= .15
        out.append(f"BRINE {k}: {b[0]:.3f} at {b[1]:,} (next {b[2]:.3f}, backwards {w:.3f})")
    print("/".join(p.split("/")[-4:]), len(F), "|", "; ".join(out), "|", "PASS" if ok > 1 else "no", flush=True)
