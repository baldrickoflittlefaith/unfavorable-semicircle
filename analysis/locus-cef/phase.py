"""phase.py DLL FOLDER: the excerpts of forward.py at the places found there (forward.txt), with the delay of a fraction of a value fitted. python3 -I -B"""
import sys, re, pathlib, numpy as np, scipy.fft as sf
src = (pathlib.Path(__file__).parent/"forward.py").read_text().split("E = []")[0]; exec(src)
for l in (pathlib.Path(__file__).parent/"forward.txt").read_text().splitlines():
    m = re.match(r"LOCUS +(\d+) at +([\d.]+) s  best ([\d.]+) at byte ([\d,]+)", l)
    if not m: continue
    n, t, v, b = int(m[1]), float(m[2]), float(m[3]), int(m[4].replace(",", "")); p = next(pathlib.Path(sys.argv[2]).glob(f"♐LOCUS {n}-*.webm"))
    x = cut(p, dur(p)*{0: 1, 1: 3, 2: 5}[int(t//8000)]/6); X = sf.rfft(x)*band(len(x)); q = np.arange(len(X))/len(x); h = f[b-400:b+60*R//2+400]; y = np.empty(2*len(h)); y[0::2] = T[0]; y[1::2] = T[h ^ 128]; y = sf.irfft(sf.rfft(y)*band(len(y)), len(y)); best = (-1, 0)
    for d in np.arange(-2, 2.01, 1/16):
        z = sf.irfft(X*np.exp(2j*np.pi*q*d), len(x))[720:720+60*R]; z = z-z.mean()
        for k in (800, 801): w = y[k:k+60*R]; best = max(best, (float(z@w/np.sqrt((z@z)*(w@w))), float(d)))
    print(f"LOCUS {n:2d} at {t:9.2f} s: {v:.3f}, with delay {best[1]:+.3f} of a value {best[0]:.3f}", flush=True)
