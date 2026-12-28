"""The main numbers of the page on CULLET, from the video's colours and the text read from its sound.
nice python -B analysis/cullet-page/check.py TEXT      TEXT: cullet_C.txt, made by analysis/sound-files/cullet_read.py"""
import re, sys, numpy as np
C = np.fromfile("viewer/composites/one-offs/cullet.rgb", np.uint8).reshape(-1, 3).astype(int); N = len(C)
print("frames %d = 722 x 722: %s; %.1f s at 30 a second; faces %d, frames left over %d" % (N, N == 722 ** 2, N / 30, N // 6, N % 6))
L = open(sys.argv[1], "rb").read().split(b"\r\n"); T = np.array([[int(x) for x in l.split(b",")] if re.fullmatch(rb"\d{1,3},\d{1,3},\d{1,3}", l) else [-999] * 3 for l in L]); n = len(T) - 1; T = T[:n]
print("whole lines %d = %.2f%% of the frames" % (n, 100 * n / N))
near = lambda A, B, k=3: (np.abs(A - B).max(1) <= k).mean()
print("line n within 3 levels of frame n in all three colours: %.4f" % near(T, C[:n]))
for s in (1, 6, 96, 384, 6000, 60000): print("   control, line n against frame n + %d: %.4f" % (s, near(T[:n - s], C[s:n])))
r = np.random.default_rng(0).permutation(n); print("   control, lines in random order: %.4f" % near(T[r], C[:n]))
m = n // 6; t, v = T[:6 * m].reshape(-1, 6, 3), C[:6 * m].reshape(-1, 6, 3); ok = (np.abs(t - v).max(2) <= 3); eq = lambda x, a, b: (x[:, a] == x[:, b]).all(1)
P = ((2, 3), (0, 5), (0, 1), (1, 2), (3, 4), (4, 5))
for nm, x in (("text", t), ("video", v)): print(nm, "| two places exactly equal, share of groups:", ", ".join("%d and %d %.3f" % (a + 1, b + 1, eq(x, a, b).mean()) for a, b in P))
print("text, both lines within 3 of the video |", ", ".join("%d and %d %.3f" % (a + 1, b + 1, eq(t, a, b)[ok[:, a] & ok[:, b]].mean()) for a, b in P))
V = C[:N // 6 * 6].reshape(-1, 6, 3); print("video, mean distance:", ", ".join("%d and %d %.2f" % (a + 1, b + 1, np.linalg.norm(V[:, a] - V[:, b], axis=1).mean()) for a, b in P))
# neighbouring faces: corners 4 and 3 of a face against corners 1 and 2 of the next
q, w = t[:, [0, 1, 2, 4]], ok.all(1); i = np.arange(m - 1); inside = i % 4 < 3; good = w[i] & w[i + 1]; J = (q[i, 3] == q[i + 1, 0]).all(1) & (q[i, 2] == q[i + 1, 1]).all(1)
print("text, faces with all lines within 3 of the video: %d; side equal to the next face's, inside a row of four %.3f, across its end %.3f" % (w.sum(), J[good & inside].mean(), J[good & ~inside].mean()))
j = np.random.default_rng(1).permutation(m - 1); print("   control, a random face instead of the next: %.5f" % ((q[i, 3] == q[j, 0]).all(1) & (q[i, 2] == q[j, 1]).all(1))[w[i] & w[j]].mean())
# the same with groups that begin at another frame
for s in range(1, 6): u = T[s:s + (n - s) // 6 * 6].reshape(-1, 6, 3); print("   groups begun %d frames later: 3 = 4 and 1 = 6 in %.3f" % (s, (eq(u, 2, 3) & eq(u, 0, 5)).mean()), end="")
print("\n   groups as they stand: %.3f" % (eq(t, 2, 3) & eq(t, 0, 5)).mean())
