"""Checks 0 and 1. nice python -B analysis/cullet-moth/first.py > analysis/cullet-moth/first.txt"""
from base import *
print("CHECK 0: the formula against each MOTH file. Chart averaged from MOTH 0-10 only")
S = np.zeros((9801, 3)); N = np.zeros(9801)
for k in range(11):
    x = moth(k)[:500000]; p, _ = place(start(k) + np.arange(len(x))); N += np.bincount(p, minlength=9801)
    for c in range(3): S[:, c] += np.bincount(p, x[:, c], 9801)
C = S / N[:, None]; np.save(TMP + "/chart.npy", C); bad = []
for k in MOTHS:
    x = moth(k)[:500000]; p, _ = place(start(k) + np.arange(len(x))); lit = x.max(1) > 8; m = np.abs(x - C[p])[lit].max(1).mean(); bad.append((round(float(m), 2), k))
print("files", len(bad), "| worst mean misfit", sorted(bad)[-3:], "| best", min(bad))
print("Repeats: share of frame-to-frame steps over 3 levels, by place in six")
for f, n in ((SERIES + "/moth-0.rgb", "MOTH 0"), (SERIES + "/moth-30.rgb", "MOTH 30"), (SERIES + "/moth-54.rgb", "MOTH 54"), (ONE + "/cullet.rgb", "CULLET")):
    if not os.path.exists(f): print(" ", n, "not held as frames"); continue
    P = load([f]); d = np.abs(np.diff(P, axis=0)).max(1); m = len(d) // 6 * 6; print(" ", n, len(P), (d[:m] > 3).reshape(-1, 6).mean(0).round(4).tolist())
print("\nCHECK 1: colours alone. Spread (sd, levels) along the three own directions of the cloud; and growth of filled cells")
for n in ("CULLET", "MOTH", "STEM", "DUAL", "LOCUS", "HARVEST", "BERING"):
    X = np.concatenate([moth(k)[::50] for k in MOTHS]) if n == "MOTH" else target(n)
    s = np.sqrt(np.linalg.eigvalsh(np.cov(X.T)))[::-1]; w, V = np.linalg.eigh(np.cov(X.T)); r = np.abs((X - X.mean(0)) @ V[:, 0])
    cells = [len(np.unique((X // q).astype(int) @ [65536, 256, 1])) for q in (4, 8, 16, 32)]
    print("  %-8s sd %s | within 5 levels of the best plane %.3f, farthest %.0f | filled cells of side 4,8,16,32: %s, growth 8-16 %.2f 16-32 %.2f" % (n, s.round(1).tolist(), (r < 5).mean(), r.max(), cells, np.log2(cells[1] / cells[2]), np.log2(cells[2] / cells[3])))
