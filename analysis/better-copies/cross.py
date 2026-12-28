"""python -B cross.py PACKEDFOLDER > cross.txt: control for BRINE: the left side of one copy with the right side of the other. If the clean result comes from the two sides of ONE coding, this must be no better than the WebM alone. BRINE 8, 10 s of hiss at 20, 60 and 140 s."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); from lib import *
P = Path(__file__).resolve().parents[2]; W = str(next((P / "brine").glob("BRINE 8-*.webm"))); M = str(next((Path(sys.argv[1]) / "Second YouTube/BRINE series").glob("*BRINE 8.mp4"))); db = lambda v: round(float(10 * np.log10(v + 1e-20)), 1)
def left_over(l, r): k = float(l @ r / (l @ l)); return db(((r - k * l) ** 2).mean()), round(1 / k, 4)
for t in (20, 60, 140):
    w, m = sound(W, t, 10, 2), sound(M, t - 1, 12, 2); d = line_up(w.sum(1), m.sum(1), R)[1]; y = np.stack([line_up(w[:, c], m[:, c], R)[0] for c in (0, 1)], 1)
    print(t, "shift", round(d / R * 1000, 3), "ms | WebM", *left_over(w[:, 0], w[:, 1]), "| MP4", *left_over(y[:, 0], y[:, 1]), "| WebM left, MP4 right", *left_over(w[:, 0], y[:, 1]), "| MP4 left, WebM right", *left_over(y[:, 0], w[:, 1]))
