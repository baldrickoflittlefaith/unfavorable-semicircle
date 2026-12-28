"""The measure of measure.py with Doom 3's program fitted together with every candidate (addition in CHECKS.txt), and how the small pictures of the real file were made.
  nice python3 -I -B analysis/lock-ico/with_doom.py LOCK.f32 DOOM3.exe HEARTHSTONE.ico"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from measure import *
S = Sound(sys.argv[1]); b = np.fromfile(sys.argv[2], "u1").astype(float); C = np.r_[0, np.cumsum(b[::-1] - b.mean())]; J = np.arange(len(C)); P, E0 = 32.69781, 126750
def doom(n):
    p = S.at[n]; m = n * n * 4; return np.stack([np.diff(np.interp((p + 16 * k + 32 * np.arange(m + 1) - E0) / P, J, C)) for k in range(-16, 17)], 1)
def score2(n, im, D):
    X = np.c_[design(im) if im is not None else np.ones(n * n * 4), D]; y = S.bytes(n, 0); a, c = folds(n); e = t = 0
    for f, h in ((a, c), (c, a)):
        w = np.linalg.lstsq(X[f], y[f], rcond=1e-8)[0]; e += ((y[h] - X[h] @ w) ** 2).sum(); t += ((y[h] - y[h].mean()) ** 2).sum()
    return 1 - e / t
def head(): print(" " * 34, *(f"{n:7}" for n in SIZES), "   mean share left")
R = {n: im for n, _, _, im, *_ in read_ico(sys.argv[3])}; I = Image.open(PICTURE).convert("RGBA"); D = {n: doom(n) for n in SIZES}; T = {}
rows_ = {"Doom 3 alone": lambda n: None, "the program's own icons": lambda n: R[n], **{"2015 picture, " + k: (lambda n, v=v: I.resize((n, n), v)) for k, v in RULES.items()}, **{"its 256, resized by " + k: (lambda n, v=v: Image.fromarray(R[256]).resize((n, n), v)) for k, v in RULES.items()}}
head()
for k, f in rows_.items(): T[k] = [score2(n, f(n), D[n]) for n in SIZES]; print(f"{k:34}", *(f"{v:7.3f}" for v in T[k]), f"{1 - np.mean(T[k]):7.3f}", flush=True)
g = T["the program's own icons"]; r = [max(T["2015 picture, " + k][i] for k in RULES) for i in range(9)]; print("squared error, real file against the best rival, size by size:", [round((1 - a) / (1 - c), 3) for a, c in zip(g, r)], "; all sizes together", round(sum(1 - a for a in g) / sum(1 - c for c in r), 3))
print("\nthe real file's own small pictures against its 256-pixel one resized (mean difference in steps of 255, colours, where solid); no sound is used"); head()
for k, v in RULES.items():
    print(f"{k:34}", *(f"{np.abs(np.asarray(Image.fromarray(R[256]).resize((n, n), v), int) - R[n].astype(int))[R[n][..., 3] == 255][:, :3].mean():7.2f}" for n in SIZES))
print("see-through byte in the corners and the middle of 256:", R[256][0, 0].tolist(), R[256][255, 255].tolist(), R[256][128, 128].tolist(), "; share solid", round(float((R[256][..., 3] == 255).mean()), 3))
