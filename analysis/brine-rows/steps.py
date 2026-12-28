"""steps.py BYTES SHOTCUT_WEBKIT: the bytes that change from row to row, in the file and in the sound. Line of BRINE 12: place in file = value + 6,243,861."""
import sys, numpy as np
u = np.load(sys.argv[1]+"/12.npy").astype(float); f = np.fromfile(sys.argv[2], np.uint8); L = 6243861
for R, s, n in ((432, 9919, 79), (256, 44077, 35)):
    a = f[s+L:s+L+R*(n+2)].astype(int); same = [(a[k*R:(k+1)*R] == a[(k+1)*R:(k+2)*R]).mean() for k in range(n)]; print(f"{R}: file from {s+L}; rows that agree with the next in 80% or more: {sum(x >= .8 for x in same)}, middle share {np.median(same):.3f}")
    n = 77 if R == 432 else 33; F = a[:n*R].reshape(n, R); U = u[s:s+n*R].reshape(n, R); ch = np.flatnonzero((F != F[0]).any(0)); c = [np.corrcoef(F[:, p], U[:, p])[0, 1] for p in ch if F[:, p].std() > 20]; sh = [np.corrcoef(np.roll(F[:, p], 7), U[:, p])[0, 1] for p in ch if F[:, p].std() > 20]
    print(f"  {len(ch)} of {R} places change in the file; {len(c)} of them by 20 or more: likeness of sound and file down the column: middle {np.median(c):.2f}, least {min(c):.2f}; with the rows moved by 7: {np.median(sh):.2f}")
    k = np.arange(n); o = []
    for p in range(R-4):
        v = np.frombuffer(F[:, p:p+4].astype(np.uint8).tobytes(), "<i4").astype(np.int64)
        if F[0, p-1] == 0xE8 and (np.diff(v) == -R).all(): o.append((s+p, int(v[0]+s+L+p+4)))
    print("  32-bit numbers after byte E8 (call) that fall by exactly the row length in every row: value in video, place in file they all point to:", o)
    m = np.median(U, 0); print("  error of the mean row against the file's constant bytes: middle %.1f, root mean square %.1f of 255" % ((lambda e: (np.median(abs(e)), e.std()))((m-F[0])[np.setdiff1d(np.arange(R), ch)])))
