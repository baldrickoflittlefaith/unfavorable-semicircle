"""The numbers on the Stabilitory Newing page. Run from the project folder: nice python3 -I analysis/newing-page/measure.py > analysis/newing-page/measure.txt
Reads the bar heights in viewer/composites/columns/ (50 bars, one byte each) and counts the frames of three videos."""
import subprocess, sys, numpy as np
sys.path.insert(0, "analysis/sn-bars")
from window import P, RULE, bounds, windows
from extract import files
W = {"rate": 128, "belt": 365, "brother": 100}; A = {n: np.fromfile(P + n + ".col", np.uint8).reshape(50, -1).astype(int) for n in W}

print("1. How many readings, and whether they fill a square")
frames = lambda f: len(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(f), "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE).stdout) // 2500
for n, step in (("rate", 1), ("belt", 2), ("brother", 30)):
    c = [frames(f) for f in files(n)]; r = [x / step for x in c]
    print(f"  {n}: {len(c)} videos, {sum(c)} frames. Readings per video {sorted(set(r[:-1]))}, last video {r[-1]:g}. Total {sum(r):g} = {sum(r) ** .5:g} squared")

print("2. Likeness of bar 3 to itself so many readings later (1 = same, 0 = no link), best of 20 to 600, and the runner-up more than 2 away that isn't a multiple")
for n, w in W.items():
    for b in (3, 2):
        x = A[n][b - 1]; r = {g: np.corrcoef(x[g:], x[:-g])[0, 1] for g in range(20, 601)}; o = sorted(r, key=r.get, reverse=True); top = o[0]
        two = next(g for g in o if min(g % top, top - g % top) > 2); print(f"  {n} bar {b}: best {top} ({r[top]:.3f}), next {two} ({r[two]:.3f}); at {w}: {r[w]:.3f}, {w - 1}: {r[w - 1]:.3f}, {w + 1}: {r[w + 1]:.3f}, {w - 5}: {r[w - 5]:.3f}")

# (part 6 needs bsdtar, and unpacks N25_CT13's own readings into a temporary folder)
print("3. The rule, with the bars in another order (1,000 orders of bars 2 to 50, first 200 frames). Share of frames that still obey")
rng = np.random.default_rng(1)
for n in W:
    a = A[n][:, :200]; best = 0; any_ = 0
    for _ in range(1000):
        s = a[np.r_[0, 1 + rng.permutation(49)]]; L = bounds(s, RULE); ok = np.all([L[w].min(0) == s[k - 1] for k, w in enumerate(RULE, 2)], 0).mean(); best = max(best, ok); any_ += ok
    print(f"  {n}: average {any_ / 1000:.5f}, best {best:.3f}")

print("4. BROTHER's colours. Values of numbers 8 and 19 that are fixed by the bars, for each height of bar 3")
a = A["brother"]; L = bounds(a, RULE); X = np.zeros((51, a.shape[1]), bool)
for k, w in enumerate(RULE, 2):
    hit = L[w] == a[k - 1]; X[w] |= hit & (hit.sum(0) == 1)
for r in (19, 29, 38):
    m = a[2] == r
    for i in (8, 19): v = L[i][m & X[i]]; print(f"  bar 3 = {r} ({m.sum()} pixels): number {i} fixed in {len(v)}: {dict(zip(*[q.tolist() for q in np.unique(v, return_counts=True)]))}; highest lower limit {L[i][m].max()}")

print("5. The 2017 text picture: RATE's heights as text, 50 characters and two for the line end. Likeness 572 = 11 x 52 characters later, as posted and with the frames in random order")
t = lambda a: np.concatenate([a.T, np.full((a.shape[1], 2), -10)], 1).ravel(); f = lambda x, g: np.corrcoef(x[g:], x[:-g])[0, 1]; a = A["rate"]; s = a[:, rng.permutation(a.shape[1])]
print("  ", {g: (round(float(f(t(a), g)), 3), round(float(f(t(s), g)), 3)) for g in (52, 571, 572, 573, 598)})

print("6. Our readings against N25_CT13's, from sources/community-wiki/docs/SN.7z: share that differ, all bars and bar 3")
import tempfile
with tempfile.TemporaryDirectory() as d:
    subprocess.run(["bsdtar", "xf", "sources/community-wiki/docs/SN.7z", "-C", d], check=True)
    for n, f in (("rate", "rate"), ("belt", "belt_mod2"), ("brother", "brother_mod30")):
        o = np.load(f"{d}/{f}.npy", allow_pickle=False).T; m = min(o.shape[1], A[n].shape[1]); q = o[:, :m] != A[n][:, :m]; print(f"  {n}: theirs {o.shape[1]}, ours {A[n].shape[1]}; differ {q.mean():.5f}, bar 3 {q[2].mean():.5f}")

print("7. RATE's bars that break the rule: how many pixels they are off")
a = A["rate"]; L = bounds(a, RULE); d = np.concatenate([L[w].min(0) - a[k - 1] for k, w in enumerate(RULE, 2)]); print("  ", dict(zip(*[q.tolist() for q in np.unique(d[d != 0], return_counts=True)])))
