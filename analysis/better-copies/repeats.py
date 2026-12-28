"""python -B repeats.py PACKEDFOLDER > repeats.txt: mark S6. The error of a copy, read from two plays of one passage inside it."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); from lib import *
H = Path(__file__).resolve().parent; P = H.parents[1]; S = Path(sys.argv[1]) / "Second YouTube"; Y = P / "archive-org/unfavorablesemicircle_201912/youtube2"; O = P / "one-offs/second-channel"; db = lambda v: 10 * np.log10(v + 1e-20)
hi = signal.butter(6, [500, 16000], "band", fs=R, output="sos"); lo = signal.butter(4, 500, "low", fs=R, output="sos"); one = lambda d, p: str(next(d.glob(p)))
J = {"FOND 0 left": ([("WebM", one(Y, "*FOND 0-*")), ("MP4", str(S / "FOND series/♐FOND 0.mp4"))], 258.19579, [30, 200, 400, 700]),
     "FOND 0 left, two turns": ([("WebM", one(Y, "*FOND 0-*")), ("MP4", str(S / "FOND series/♐FOND 0.mp4"))], 516.39159, [30, 200, 400, 700]),
     "HOLDOUT / RESET STRANGE YD": ([("HOLDOUT WebM", str(O / "HOLDOUT.webm")), ("HOLDOUT MP4", str(S / "♐HOLDOUT.mp4")), ("RESET in use", one(O, "RESET*")), ("RESET packed", str(S / "♐RESET_STRANGE_YD.mp4"))], 705.09798, [600, 1000, 1400, 1900]),
     "GOLDEN": ([("WebM", one(O, "*GOLDEN*")), ("MP4", str(S / "♐GOLDEN.mp4"))], 4273.529, [3600, 4200, 4800, 5300]),
     "HARVEST": ([("WebM", one(O, "*HARVEST*")), ("MP4", str(S / "♐HARVEST.mp4"))], 1067.224, [1787, 1805, 1825, 1845]),
     "LOCUS 2": ([("WebM", one(Y, "*LOCUS 2-*")), ("MP4", str(S / "LOCUS series/♐LOCUS 2.mp4"))], 3193.088, [4800, 5400, 6000, 6900])}
for name, (F, T, at) in J.items():
    for kind, f in F:
        row = []
        for t in at:
            ch = 2 if "FOND" in name else 1; a = sound(f, t, 10, ch)[:, 0]; b, d, l = line_up(a, sound(f, t + T - 1, 12, ch)[:, 0], R); g = np.dot(a, b) / max(np.dot(b, b), 1e-12)
            row.append((l, *(db((signal.sosfiltfilt(s, a - g * b) ** 2).mean() / 2 / (signal.sosfiltfilt(s, a) ** 2).mean()) for s in (hi, lo))))
        print(f"{name:28s} {kind:13s} likeness of plays {' '.join(f'{r[0]:.3f}' for r in row)} | error 500 Hz-16 kHz {' '.join(f'{r[1]:6.1f}' for r in row)} dB | below 500 Hz {' '.join(f'{r[2]:6.1f}' for r in row)} dB", flush=True)
