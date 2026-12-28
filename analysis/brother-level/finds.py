"""Step 1, second half: is there a drawn outline at each line found? And step 4e: a cut through the middle?   -> finds.txt"""
from cuts import *
log = open(OUT + "finds.txt", "w")
def say(*a): print(*a); print(*a, file=log, flush=True)
d, f, lim = run(g); S = sides(0, 0, 150); lit = g > 30
for k, p in (("u", lit), ("v", lit[::-1])):
    for u, w, n, m in f[k]:
        if any(s[0] == k and share({k: [(u, w, n, m)]}, s) > .1 for s in S): continue
        a, b = w * ST, w * ST + (n - 1) * ST + W; v = np.arange(a, b); sh = []
        for l in range(u - 7, u + 9):
            vv = v[(v + l) % 2 == 0]; sh.append(p[((vv - l) // 2) % 512, ((vv + l) // 2) % 512].mean())
        at, before, after = max(sh[6:10]), np.mean(sh[:5]), np.mean(sh[11:]); o = 511 if k == "v" else 0
        say(f"{'column - row' if k == 'u' else 'column + row'} = {u + o}|{u + o + 1}, {a - o} to {b - o}, D {m:.2f}: lit share before {before:.2f}, fullest line at the place {at:.2f}, after {after:.2f}; {'outline drawn' if at >= 1.5 * max(before, after) else 'no outline'}")
for k in "uv":
    x = d[k]; fin = x[~np.isnan(x)]; z = [np.nanmin(np.stack([x[e % 512, (np.arange(x.shape[1]) + (0 if e >= 0 else round(-512 / ST))) % x.shape[1]] for e in range(-3, 4)]), 0)][0]; mids = [np.nanmean(z[[j % x.shape[1] for j in range(-13, 8)]])]
    allz = np.array([np.nanmean(np.nanmin(x[max(0, l - 3):l + 4], 0)) for l in range(3, 509)]); say(f"4e, line through the middle ({k}): mean of the lowest D within 3 lines over the octagon {mids[0]:.3f}; the same at all other lines, middle {np.median(allz):.3f}, share lower {np.mean(allz <= mids[0]):.3f}")
