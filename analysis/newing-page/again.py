"""Main figures of the Stabilitory Newing page, measured again straight from the videos, apart from the saved bar heights.
Run from the project folder: nice python3 -B analysis/newing-page/again.py > analysis/newing-page/again.txt
Also writes the picture of bar 3 of RATE, by the same short recipe that the page gives."""
import re, subprocess, numpy as np
from pathlib import Path
num = lambda p: int(re.search(r"(?:BROTHER|BELT) (\d+)", p.name)[1])
S = {"rate": ([Path("one-offs/stabilitory-newing/RATE.webm")], 1, 128), "brother": (sorted(Path("stabilitory-newing-BROTHER").iterdir(), key=num), 30, 100), "belt": (sorted(Path("stabilitory-newing-BELT").iterdir(), key=num), 2, 365)}
def heights(f, step):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(f), "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, 50, 50); return len(a), (a[step // 2::step, :38] > 127).sum(1).astype(np.uint8).T
def low(k): return (k + 1) // 2 + 1
for n, (files, step, w) in S.items():
    c, h = zip(*[heights(f, step) for f in files]); a = np.concatenate(h, 1).astype(int); saved = np.fromfile(f"viewer/composites/columns/{n}.col", np.uint8).reshape(50, -1)
    print(f"{n}: {len(files)} videos, {sum(c)} frames, last video {c[-1]} frames; {a.shape[1]} sets of bars, {w} x {w} = {w * w}. Same as the saved heights: all bars {(a == saved).mean():.5f}, bar 3 {(a[2] == saved[2]).mean():.5f}")
    print("   bar 1 always full:", bool((a[0] == 38).all()), " smallest and greatest height of bars 2 to 50:", a[1:].min(), a[1:].max())
    r = lambda k, g: np.corrcoef(a[k - 1][g:], a[k - 1][:-g])[0, 1]
    for k in (3, 2): q = {g: r(k, g) for g in range(20, 601)}; b = max(q, key=q.get); print(f"   bar {k}: best row length {b} ({q[b]:.3f}); at {w} {q[w]:.3f}, one less {q[w - 1]:.3f}, one more {q[w + 1]:.3f}")
    print("   likeness of each bar at the row length:", " ".join(f"{k}:{r(k, w if n != 'brother' else 200):.2f}" for k in range(2, 51)))
    L = np.full((51, a.shape[1]), -1)
    for k in range(2, 51): L[low(k):min(k, 38) + 1] = np.maximum(L[low(k):min(k, 38) + 1], a[k - 1])
    ok = np.all([L[low(k):min(k, 38) + 1].min(0) == a[k - 1] for k in range(2, 51)], 0); print(f"   sets of bars that obey the rule: {ok.mean():.5f}, {int((~ok).sum())} do not")
    X = {i: np.any([(L[low(k):min(k, 38) + 1] == a[k - 1]).sum(0) * (L[i] == a[k - 1]) == 1 for k in range(max(2, i), 51) if low(k) <= i <= min(k, 38)], 0) for i in (3, 8, 19)}
    print("   numbers 3, 8 and 19 all certain:", int((X[3] & X[8] & X[19]).sum()), f"= {(X[3] & X[8] & X[19]).mean():.4f}")
    if n == "rate": m = (L[3] >= 6) & (L[3] <= 15); print(f"   number 3 from 6 to 15: {int(m.sum())} pixels; number 8 higher by 5 or more in {(L[8][m] >= L[3][m] + 5).mean():.3f}")
