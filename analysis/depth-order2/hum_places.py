"""Every moment in BRINE where the recording's hum is on, down to 0.05 s.  python -B hum_places.py CLEANDIR"""
import sys, pathlib, numpy as np; from scipy.signal import butter, sosfiltfilt
R = 22050; so = butter(3, [40, 200], "band", fs=R, output="sos"); E = {}
for q in sorted(pathlib.Path(sys.argv[1]).glob("BRINE *.npy"), key=lambda q: int(q.name.split("-")[0][6:])): y = sosfiltfilt(so, np.load(q).astype(float)); E[q.name.split("-")[0]] = np.sqrt(np.convolve(y**2, np.ones(661)/661, "same"))[::110]
kn = [("BRINE 0", 34, 35.3), ("BRINE 0", 105.4, 106.6), ("BRINE 0", 134.8, 137.1), ("BRINE 2", 104.8, 109.9), ("BRINE 3", 130.9, 133.8), ("BRINE 7", 84.1, 89.2), ("BRINE 8", 98.9, 105.4), ("BRINE 9", 174.8, 177.5)]
lv = [np.median(E[n][int(a*R/110):int(b*R/110)]) for n, a, b in kn]; print("hum in the known stretches:", [f"{v:.4f}" for v in lv]); L = np.median(lv)
for n, e in E.items():
    on = e > L/4; d = np.flatnonzero(np.diff(np.r_[0, on, 0])); seg = []
    for a, b in zip(d[::2], d[1::2]):
        if seg and a - seg[-1][1] < 40: seg[-1][1] = b
        else: seg.append([a, b])
    print(f"{n}: hiss left, middle {np.median(e)/L:.3f}, highest 1% {np.quantile(e, .99)/L:.3f} of the hum | on: " + ", ".join(f"{a*110/R:.2f}-{b*110/R:.2f} (peak {e[a:b].max()/L:.1f})" for a, b in seg if (b-a)*110/R > .05))
