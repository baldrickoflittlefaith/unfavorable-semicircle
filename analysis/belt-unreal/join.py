"""join.py PIECES_DIR OUTDIR CLASSES.pkl : the readings that overlap2.py found to be the same rows are laid together (links of 0.9 and more only), brought to one loudness and averaged with weights; then the loudness of the whole is set by the rule with its carry, and whole sizes are solved as in table.py. Check: halves of the readings against each other."""
import sys, glob, os, re, pickle, numpy as np
sys.argv, a = [sys.argv[0], sys.argv[1]+"/20_274.46_L.npz", os.devnull], sys.argv
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()): from table import solve
from lib import w8
R = {os.path.basename(f)[:-4]: np.load(f) for f in glob.glob(a[1]+"/*.npz")}; D = {k: r["D"] for k, r in R.items()}; L = [(m[2], m[3], int(m[4]), float(m[1])) for l in open("overlap2.txt") if (m := re.match(r"([\d.]+)  (\S+) and (\S+): shift (-?\d+), ", l)) and float(m[1]) >= .9]
C = pickle.load(open(a[3], "rb")); c = [39, 40, 47, 51, 52]; done = set(); np.set_printoptions(linewidth=180, suppress=True)
def solver(O): return solve
def carry(O): p = O[:, 2]; r0 = w8(p[1:]-p[:-1]-O[:-1, 0]); k = p[:-1] % 256+O[:-1, 0] % 256 >= 256; r1 = w8(O[1:, 3]-O[:-1, 3]-k-1); return np.minimum((r0/5)**2, 9).mean()
for k0 in sorted(D, key=lambda k: -len(D[k])):
    if k0 in done: continue
    pos = {k0: 0}; q = [k0]
    while q:
        x = q.pop()
        for u, v, s, _ in L:
            if u == x and v not in pos: pos[v] = pos[x]+s; q.append(v)
            if v == x and u not in pos: pos[u] = pos[x]-s; q.append(u)
    done |= set(pos)
    if len(pos) < 3 : print("alone or few:", pos); continue
    lo = min(pos.values()); N = max(pos[k]-lo+len(D[k]) for k in pos); X = np.full((len(pos), N, 68), np.nan)
    for i, k in enumerate(pos): X[i, pos[k]-lo:pos[k]-lo+len(D[k])] = D[k]
    A = X[0]
    for _ in range(4):                                # loudness of each reading against the average
        for i in range(len(X)):
            m = ~np.isnan(X[i, :, 0]) & ~np.isnan(A[:, 0])
            if m.sum() > 5: x, y = X[i][m][:, c], A[m][:, c]; x = x-x.mean(0); y = y-y.mean(0); X[i] *= (x*y).sum()/(x*x).sum()
        A = np.nanmedian(X, 0); A = np.where(np.isnan(A), 0, A); n_ = (~np.isnan(X[:, :, 0])).sum(0); A[n_ == 0] = np.nan
    e = [np.nanmedian(abs(X[i][:, c]-A[:, c])) for i in range(len(X))]; ok = [i for i in range(len(X)) if e[i] < 3*np.median(e)]; A = np.nanmean(X[ok], 0); s = np.percentile(abs(A[:, [39, 51, 52]][~np.isnan(A[:, 0])]), 99.5); O = lambda g: A[:, [47, 48, 51, 52, 53]]*g
    G = np.geomspace(.8, 1.3, 120)*128/s; m = ~np.isnan(A[:, 0]); g = min(G, key=lambda g: carry(O(g)[m])); A = A*g; h1, h2 = (np.nanmedian(X[ok[j::2]], 0)*g for j in (0, 1)); half = np.nanmedian(abs(w8(h1-h2)[:, c]), 0)
    O = np.c_[A[:, [47, 48, 51, 52, 53]]][m]; print(f"\nSTRETCH of {len(pos)} readings, {len(ok)} used, {m.sum()} rows, readings a row {np.median(n_):.0f}; from {sorted(pos, key=lambda k: pos[k])[:3]}; likest halves differ by {half.round(1)}; carry misfit {carry(O):.2f}"); r0 = w8(O[1:, 2]-O[:-1, 2]-O[:-1, 0]); print("  rule within 8 of 256: %d of %d, middle miss %.1f" % ((abs(r0) <= 8).sum(), len(r0), np.median(abs(r0))))
    B = A[m]; kd = B[:, 23]; ch = [0]+[i for i in range(3, len(B)-2) if abs(np.median(kd[i:i+3])-np.median(kd[i-3:i])) > 12]+[len(B)]; print("  kind (class) every 8 rows", kd[::8].round().astype(int), "\n  owner", B[::8, 31].round().astype(int), B[::8, 32].round().astype(int), "\n  name", B[::8, 35].round().astype(int), B[::8, 36].round().astype(int)); print("  number", (np.round(B[:, 39]).astype(int) % 256+256*(np.round(B[:, 40]).astype(int) % 256))[:40]); print("  third byte of position %.1f" % np.median(B[:, 53]))
    np.savez(f"{a[2]}/join_{k0}.npz", O=O, D=B, n=n_[m])
