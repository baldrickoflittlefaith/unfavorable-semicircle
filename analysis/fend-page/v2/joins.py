"""The 38 entries in which the old and the new joined FEND differ, and what they change.   nice PYTHON -B analysis/fend-page/v2/joins.py WORK > analysis/fend-page/v2/joins.txt   (project folder; WORK: files of dual-faces/decode.py)"""
import sys, numpy as np; sys.path.insert(0, "analysis/dual-faces"); from decode import rgb
F = [rgb(np.load(f"{sys.argv[1]}/fend-{v}-webm.npy")).astype(float) for v in range(20)]; print("frames in each video", {len(f) for f in F})
old, new = np.concatenate([f[:50000] for f in F])[2:], np.concatenate([f[2:50002] for f in F]); n = len(old); N = 29403
print("entries from the start of chart 1: old", n, "new", len(new)); d = np.flatnonzero((old != new[:n]).any(1)); print("places at which they differ:", len(d), "| all at 50,000 v - 2 or - 1:", bool(np.isin(d, [50000 * v - k for v in range(1, 20) for k in (1, 2)]).all()))
for k in range(3): print("chart", k + 1, "entries that differ:", int(((d >= N * k) & (d < N * (k + 1))).sum()))
S = lambda x: x[3 * N:3 * N + (len(x) - 3 * N) // 3 * 3].reshape(-1, 3, 3); a, b = S(old), S(new); print("second list: old", len(a), "squares and", (len(old) - 3 * N) % 3, "corners; new", len(b), "squares and", (len(new) - 3 * N) % 3, "corner(s)")
q = np.flatnonzero((a != b[:len(a)]).any((1, 2))); m = np.linalg.norm(a[q].mean(1) - b[q].mean(1), axis=1); print("squares that differ:", len(q), "| their middles move by (levels): middle %.2f, most %.2f" % (np.median(m), m.max()))
c = np.array([127.69, 127.44, 98.19]); B = lambda x: np.bincount((x.mean(1) > c) @ [4, 2, 1], minlength=8); print("eight boxes, old", B(a).tolist(), "new", B(b).tolist())
print("the square added at the end", b[-1].round(1).tolist(), "| the one before", b[-2].round(1).tolist(), "| the corner left over", new[-1].round(1).tolist())
print("\njoin | places in the square of the two entries | old entries (frames 0, 1 of the next video) | new (frames 50,000, 50,001) | largest step inside the cut squares, old, new")
for v in range(1, 20):
    p = np.array([50000 * v - 2, 50000 * v - 1]); w = [t for t in range(50000 * v - 5, 50000 * v + 4) if t % 3 != 2 and (t in p or t + 1 in p)]; g = lambda x: max(np.abs(x[t + 1] - x[t]).max() for t in w)
    print(f"{v - 1:2d}-{v:<2d} | {(p % 3 + 1).tolist()} | {old[p].round(1).tolist()} | {new[p].round(1).tolist()} | {g(old):.1f}, {g(new):.1f}")
# chart 2, where the net tells what the two entries must be: each corner is predicted from the same corner of the neighbouring squares of the row
C = new[N:2 * N].reshape(99, 99, 3, 3); O = old[N:2 * N].reshape(99, 99, 3, 3); s = (49998 - N) // 3; r, k = divmod(s, 99); j = [(p - N) % 3 for p in (49998, 49999)]; print("\nCHART 2: the cut square is row", r + 1, "square", k + 1, "corners in it", [x + 1 for x in j])
for name, X in (("frames 0, 1 of FEND 1 (old)", O), ("frames 50,000, 50,001 of FEND 0 (new)", C)):
    for t in j: print("  %-40s corner %d: off the mean of the squares before and after by %s" % (name, t + 1, np.abs(X[r, k, t] - (X[r, k - 1, t] + X[r, k + 1, t]) / 2).round(2).tolist()))
E2 = np.abs(C[:, 1:-1] - (C[:, :-2] + C[:, 2:]) / 2).max(-1); print("  the same for all other squares of the chart, largest of the three colours: middle %.2f, 90%% under %.2f, 99%% under %.2f" % tuple(np.quantile(E2, [.5, .9, .99])))
