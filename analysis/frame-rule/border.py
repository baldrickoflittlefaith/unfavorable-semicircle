"""M of CHECKS.txt. nice PYTHON -B analysis/frame-rule/border.py > analysis/frame-rule/border.txt"""
from math import comb
from core import *
X = [rd(f"series/clean-{i}")[1:] for i in range(8)]; on = [x.mean(1) > 15 for x in X]; n = len(X[0]); c = cells("31", 0, 3.2); K = [place(n, "31", e) for e in c]
def share(sel, k, col): j = k % 512 == col - 1; return np.concatenate([on[i][j] for i in sel]).mean()
for t, s in (("even videos", range(0, 8, 2)), ("odd videos", range(1, 8, 2)), ("all", range(8))):
    v = np.array([share(s, k, 512) for k in K]); o = np.argsort(v, kind="stable")[:6]; print(f"{t}: share of bright pixels in column 512, lowest cells: " + ", ".join(f"{float(c[j]):.3f} ({v[j]:.4f})" for j in o) + f"; middle of all cells {np.median(v):.3f}")
k1, k2 = place(n, "31", cell_of(OLD, "31")), place(n, "31", cell_of(NEW("31"), "31")); print("columns 509 to 512 and 1 to 4, share of bright pixels, the rule:", [round(share(range(8), k1, q), 3) for q in (509, 510, 511, 512, 1, 2, 3, 4)]); print("   column 1 by video:", [round(share([i], k1, 1), 2) for i in range(8)])
f = np.flatnonzero((k1 != k2) & (np.arange(n) > 100)); f = f[k1[f] % 512 == 511]; g = np.flatnonzero((k1 != k2) & (np.arange(n) > 100)); g = g[k2[g] % 512 == 511]
print(f"frames that stand on column 512 only under ffmpeg 2.8 to 3.4: {len(f)} a video; only under today's ffmpeg: {len(g)} a video")
for t, s in (("even videos", range(0, 8, 2)), ("odd videos", range(1, 8, 2)), ("all", range(8))):
    a = sum(int((~on[i][f]).sum()) for i in s), sum(len(f) for i in s); b = sum(int((~on[i][g]).sum()) for i in s), sum(len(g) for i in s); print(f"   {t}: black under the first {a[0]} of {a[1]}, under the second {b[0]} of {b[1]}")
# sign test: each such row is one vote where the two frames differ
for i in range(8): print(f"   CLEAN {i}: rows and brightness of the frame, first program:", [(int(k1[q] // 512) + 1, int(X[i][q].mean())) for q in f], "| second:", [(int(k2[q] // 512) + 1, int(X[i][q].mean())) for q in g])
votes = [(~on[i][q], 1) for i in range(8) for q in f] + [(~on[i][q], 0) for i in range(8) for q in g]; right = sum(1 for v, w in votes if v == w); N = len(votes); print(f"votes: a frame is black where the first program puts it on the line, or bright where only the second does: {right} of {N}; by luck p = {sum(comb(N, j) for j in range(right, N + 1)) / 2 ** N:.2g} if black and bright were equally frequent; share of bright pixels in column 511 is {share(range(8), k1, 511):.2f}")
