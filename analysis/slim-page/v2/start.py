"""What do the first frames of each SLIM video show?   nice PYTHON -B analysis/slim-page/v2/start.py MP4FOLDER > analysis/slim-page/v2/start.txt      (25 December 2026)
Seen by looking at the first ten frames, after first_two.py: in every file frames 0 to 4 look like corners c, a, b, b, c of the first square of that file (a, b, c = the order in which the list sends them), and from frame 3 on every frame is at its place. Written before this run:
PASS if the 11 frames 0, 1, 2 of the four files that have a reference (the other frames of the same corner in the same round, one of them at least) lie within 10 levels of c, a, b in at least 10 cases, the tint allowed, and if this fits better than the three corners of every other square within 2,000 squares of the right one, in the same rounds.
Also printed: the older reading (frames 0 and 1 = the corners before; frame 2 = a), and the same five-frame pattern at 200 random borders inside the videos, where it must not occur."""
import sys, io, contextlib, numpy as np
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open("analysis/slim-page/v2/first_two.py").read(), "first_two.py", "exec"), globals())
first = {v * N + d for v in range(4) for d in (0,)}                      # the place of frame 2 of each file is left out of all references
def ref(i, skip=()):
    if i < 0 or i >= len(D): return None
    r, p = divmod(i, R); q = np.array(g[int(P[p])]) + r * R; q = q[(q < len(D))]; q = np.array([x for x in q if x not in first and x not in skip], int)
    if not len(q): return None
    u = q[quiet_at[q]]; return np.median(D[u], 0) if len(u) else np.percentile(D[q], 75, 0)
off = lambda x, i, skip=(): (lambda c: np.nan if c is None else tdist(x, c))(ref(i, skip))
print("levels from the corner, tint allowed: c, a, b, b, c expected in frames 0 to 4"); Z = []
for v in range(4):
    s = v * N; z = [off(C[v][0], s + 2, (s + 2,)), off(C[v][1], s), off(C[v][2], s + 1, (s + 1,)), off(C[v][3], s + 1, (s + 1,)), off(C[v][4], s + 2, (s + 2,))]; Z += z[:3]
    print(f"   SLIM {v}, square {s // 3 % 4710} of round {s // R + 1}: {np.round(z, 1).tolist()} | older reading, frames 0, 1, 2 as places {(s - 2) % R}, {(s - 1) % R}, {s % R}: {np.round([off(C[v][j], s - 2 + j) for j in range(3)], 1).tolist()} | frames 0 and 4 {C[v][0].tolist()} {C[v][4].tolist()}, frames 2 and 3 {dist(C[v][2], C[v][3]):.1f} apart")
Z = np.array(Z); print(f"   of {(~np.isnan(Z)).sum()} frames with a reference {(Z < 10).sum()} lie within 10 levels, middle {np.nanmedian(Z):.1f}")
def fit(t):
    z = []
    for v in range(4):
        s = v * N + 3 * t
        for j, k in ((0, 2), (1, 0), (2, 1)):
            q = off(C[v][j], s + k)
            if not np.isnan(q): z.append(np.log(3 + q))
    return (np.mean(z), len(z)) if len(z) >= 9 else (np.nan, len(z))
base = np.nanmean(np.log(3 + Z)); oth = np.array([fit(t)[0] for t in range(-2000, 2001) if t]); print(f"   score of the right squares {np.exp(base) - 3:.1f}; best of {(~np.isnan(oth)).sum()} other squares {np.exp(np.nanmin(oth)) - 3:.1f}, middle {np.exp(np.nanmedian(oth)) - 3:.1f}")
eq = np.linalg.norm(np.diff(D, axis=0), axis=1); at = np.arange(3, len(D) - 3, 3); print(f"   inside the videos a square's first two frames are equal within 1 level in {(eq[at] < 1).sum()} of {len(at)} squares; at the start of a file in {sum(dist(C[v][2], C[v][3]) < 1 for v in range(4))} of 4")
mis = [off(C[v][f], v * N + f - 2) for v in range(4) for f in list(range(3, 63)) + list(range(21542, 21602))]; print(f"   frames 3 to 62 and the last 60 of each file against the corner due: middle {np.nanmedian(mis):.1f}, over 15 levels {np.nanmean(np.array(mis)[~np.isnan(mis)] > 15):.0%}; the same frames against the corner due 30 places on: {np.nanmedian([off(C[v][f], v * N + f + 28) for v in range(4) for f in list(range(3, 63)) + list(range(21500, 21560))]):.1f}")
