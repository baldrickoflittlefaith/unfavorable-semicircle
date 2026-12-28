"""F of CHECKS.txt: which pixel of BRILL's published picture does each of the first frames of BRINE 0 to 15 show?
Run from the project folder:  nice PYTHON -B analysis/first-frames/brine_start.py > analysis/first-frames/brine_start.txt"""
import numpy as np
from PIL import Image
Q = np.asarray(Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg").convert("RGB")).reshape(-1, 3).astype(float); rd = lambda p: np.fromfile(f"viewer/composites/{p}.rgb", np.uint8).reshape(-1, 3).astype(float)
X = [rd(f"brine/{k}") for k in range(16)]; P = np.arange(-12, 31); lg = lambda a, b: np.log(3 + np.linalg.norm(a - b, axis=-1))
def cost(f, p, K=range(16)): return np.mean([lg(X[k][f], Q[1e4.__int__() * k + p]) for k in K if 10000 * k + p >= 0])
print("frame: best pixel (score), second; expected in step: floor((f - 2 + 0.35) x 1.85). Score = mean of log(3 + levels) over the 16 videos")
for f in range(13):
    z = np.array([cost(f, p) for p in P]); o = np.argsort(z)[:3]; print(f"   frame {f}: best {[(int(P[i]), round(float(z[i]), 2)) for i in o]} | in step {int(np.floor((f - 1.65) * 1.85))} | middle of all {np.median(z):.2f}")
R = {"as SLIM (4 0 2)": (4, 0, 2), "first three times (0 0 0)": (0, 0, 0), "what stands before (-4 -2 0)": (-4, -2, 0), "in step without extra (0 2 4)": (0, 2, 4), "one extra (0 0 2)": (0, 0, 2)}
for n, p in R.items(): print(f"   reading {n}: {np.mean([cost(f, q) for f, q in enumerate(p)]):.3f}  by frame {[round(cost(f, q), 2) for f, q in enumerate(p)]}")
print("each video: frames 0 to 5 and the pixels 0 to 8"); 
for k in range(16): print(f"   BRINE {k}: frames {X[k][:6].astype(int).tolist()} | pixels {Q[10000 * k:10000 * k + 9].astype(int).tolist()}")
b = rd("one-offs/brill-49999-long"); print("BRILL 49999 long, frames 0 to 5", b[:6].astype(int).tolist(), "| pixels 0 to 8", Q[:9].astype(int).tolist(), "| last", b[-3:].astype(int).tolist(), Q[49994:50001].astype(int).tolist())
print("ends: frames 5400 to 5406 against the pixels due"); 
for f in range(5400, 5407): z = np.array([np.mean([lg(X[k][f], Q[10000 * k + p]) for k in range(16)]) for p in range(9980, 10010)]); o = np.argsort(z)[:2]; print(f"   frame {f}: best {[(int(9980 + i), round(float(z[i]), 2)) for i in o]} | in step {int(np.floor((f - 1.65) * 1.85))}")
