"""LANYARD: when does the wave last exceed 0.7 of full height? Listed without a mark. From the project folder: nice PYTHON -B analysis/lanyard-page/half.py > analysis/lanyard-page/half.txt"""
import sys; sys.path.insert(0, "analysis/lanyard-page")
from measure import *
x = sound(FILE); a = np.abs(x)
for v in (.6, .65, .7, .8, .9): t = np.flatnonzero(a > v) / R; print(f"over {v}: {len(t)} samples, last at {t[-1]:.3f} s; after 40 s {int((t > 40).sum())}, after 41 s {int((t > 41).sum())}")
print("largest value in each 4 s:", [round(float(a[i * 4 * R:(i + 1) * 4 * R].max()), 2) for i in range(22)])
for n, lo, hi in (("all", 0, 0), ("under 150 Hz", 0, 150), ("400 to 1,000 Hz", 400, 1000), ("2,000 to 3,800 Hz", 2000, 3800)): y = x if n == "all" else band(x, lo, hi); print(n, "middle level of pieces of 0.05 s, dB, in each 8 s:", [round(float(np.median(level(y[i * 8 * R:(i + 1) * 8 * R], 2205))), 1) for i in range(11)])
