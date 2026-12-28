"""python -B slim.py PACKEDFOLDER > slim.txt: the MP4 files that analysis/slim-right used as "the MP4 copy" (viewer/mp4/series) against the WebM and YouTube's own MP4. Right side, four pieces of 10 s; what is left over in dB."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); from lib import *
P = Path(__file__).resolve().parents[2]; Y = P / "archive-org/unfavorablesemicircle_201912/youtube2"; K = Path(sys.argv[1]) / "Second YouTube/SLIM series"; db = lambda v: float(10 * np.log10(v + 1e-20))
def d(f, g):
    o = []
    for t in (60, 200, 340, 480):
        a, b = sound(str(f), t, 10, 2)[:, 1], sound(str(g), t - 1, 12, 2)[:, 1]; y, s, l = line_up(a, b, R); k = (a @ y) / (y @ y); o.append(f"{l:.4f}/{db(((a - k * y) ** 2).mean() / (a ** 2).mean()):.1f}")
    return " ".join(o)
for n in range(4):
    v, w, m = P / f"viewer/mp4/series/slim-{n}.mp4", next(Y.glob(f"♐SLIM {n}-*.webm")), K / f"♐SLIM {n}.mp4"
    print(f"SLIM {n}: likeness/left over, viewer with WebM {d(v, w)} | viewer with YouTube's MP4 {d(v, m)} | WebM with YouTube's MP4 {d(w, m)}")
w, m = next(Y.glob("♐SLIM 1-*.webm")), K / "♐SLIM 3.mp4"; print("SLIM 1 WebM with the MP4 named SLIM 3:", d(w, m)); print("files named SLIM 1 and SLIM 2 in the RAR are the same bytes:", (K / "♐SLIM 1.mp4").read_bytes() == (K / "♐SLIM 2.mp4").read_bytes())
