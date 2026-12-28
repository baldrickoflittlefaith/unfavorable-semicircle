"""moth_square.py DIR: is one colour of MOTH's chart a small square of six frames, 1 2 3 3 4 1? The test and its marks are in CHECKS.txt -> results/moth_square.txt
Run: nice python -B analysis/frame-rate/moth_square.py DIR"""
import glob, itertools, re, sys
import numpy as np
src = open("analysis/frame-rate/moth.py").read(); exec(src[src.index("G = ["):src.index("acc = {}")].replace("results/moth.txt", "results/moth_square.txt"))
R = {}
for p in sorted(glob.glob(sys.argv[1] + "/series_moth-*.npy")):
    k = int(re.search(r"moth-(\d+)", p)[1]); m = np.load(p, mmap_mode="r"); extra = len(m) == 1000001; x = np.asarray(m[int(extra):, :3], float); first = k * 1000000 - (1668 if k > 47 else 0)
    row, col, j, hold, fw = place(first + np.arange(len(x))); a = -first % 6; n = (len(x) - a) // 6 * 6; g = x[a:a + n].reshape(-1, 6, 3); J = j[a:a + n].reshape(-1, 6); H, F = hold[a:a + n:6], fw[a:a + n:6]
    calm = (J[:, 0] >= 24) & (H >= 54) & (J[:, 5] == J[:, 0] + 5) & (g[:, :, 0].min(1) > 25) & (np.ptp(g, axis=1).max(1) < 1.5); g = g - g.mean(1, keepdims=True); trend = (np.arange(6) - 2.5)
    for d in (True, False):
        q = g[calm & (F == d)]
        if len(q) > 3000: R.setdefault(d, []).append((k, len(q), q.mean(0)))
for d, v in R.items():
    M = np.array([x[2] for x in v]); mean = M.mean(0); se = M.std(0, ddof=1) / len(M) ** .5; say(f"\nread {'forwards' if d else 'backwards'}: {len(v)} videos, {sum(x[1] for x in v):,} groups. Mean of Y, U, V at places 1 to 6, in thousandths of a level (standard error between videos)")
    for i in range(6): say(f"  {i + 1}:", "  ".join("%+6.1f (%.1f)" % (1000 * mean[i, c], 1000 * se[i, c]) for c in range(3)))
    dist = sorted((np.linalg.norm(mean[a] - mean[b]) * 1000, f"{a + 1}-{b + 1}") for a, b in itertools.combinations(range(6), 2)); say("  pairs, nearest first:", " ".join("%s %.1f" % (n, x) for x, n in dist))
    c1, c2, c3, c4 = (mean[0] + mean[5]) / 2, mean[1], (mean[2] + mean[3]) / 2, mean[4]; say("  1+3 against 2+4: %.1f, mean side %.1f" % (1000 * np.linalg.norm(c1 + c3 - c2 - c4) / 2, 250 * sum(np.linalg.norm(a - b) for a, b in ((c1, c2), (c2, c3), (c3, c4), (c4, c1)))))
    near = [sorted((np.linalg.norm(x[a] - x[b]), (a, b)) for a, b in itertools.combinations(range(6), 2))[:2] for x in M]; say("  videos in which the two nearest pairs are 3-4 and 1-6:", sum({n[0][1], n[1][1]} == {(2, 3), (0, 5)} for n in near), "of", len(M))
