"""Which character does the only surviving copy of a lost BRILL video say?  It is somebody's re-recording, so try small
speed changes and several frequency bands.  Usage: python3 -I analysis/brill-37067.py FILE"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools")); sys.dont_write_bytecode = True
import transcribe as T
a0 = T.sound(sys.argv[1])
for lo, hi in ((90, 1700), (150, 1000), (300, 1700), (90, 700)):
    T.BAND = (lo, hi); known = T.templates(); rows = []
    for speed in np.arange(.97, 1.0301, .0025):
        a = T.band(np.interp(np.arange(0, len(a0), speed), np.arange(len(a0)), a0))
        spec, pw = np.fft.rfft(a, T.SIZE), np.concatenate([[0], np.cumsum(a * a)])
        for c, (t, norm, n) in known.items():
            r = np.fft.irfft(spec * t, T.SIZE)[:len(a) - n]
            r = np.abs(r) / np.maximum(1e-9, np.sqrt(np.maximum(pw[n:n + len(r)] - pw[:len(r)], pw[-1] * 1e-3)) * norm)
            rows.append((r.max().round(3), c, round(r.argmax() / T.RATE, 2), round(speed, 4)))
    best = {}
    for x in sorted(rows, reverse=True): best.setdefault(x[1], x)
    print(f"{lo}-{hi} Hz:", "  ".join(f"{c} {s:.3f} at {t}s speed {v}" for s, c, t, v in list(best.values())[:4]))
