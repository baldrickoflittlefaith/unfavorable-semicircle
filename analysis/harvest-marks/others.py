"""python others.py : check 1, rows of marks in other pictures and in every saved colour file."""
import glob, os, numpy as np
src = open("analysis/harvest-marks/read.py").read(); i = src.index("def markrow"); j = src.index("rgb = np.delete"); exec(src[i:j])
D = "viewer/composites/"; PIC = [("one-offs/golden", 769, 1), ("one-offs/loyal", 256, 1), ("one-offs/jalvinsach", 500, 1), ("one-offs/rapid", 500, 1), ("one-offs/stem", 1000, 1), ("one-offs/port", 332, 25 / 30), ("one-offs/run", 449, 25 / 30), ("one-offs/node", 699, 25 / 30), ("one-offs/cfo", 365, 25 / 30), ("one-offs/gen", 240, 25 / 30)] + [(f"series/broad-{k}", 1000, 1) for k in range(10)] + [(f[len(D):-4], 512, 23 / 30) for f in sorted(glob.glob(D + "series/brother-*.rgb"))] + [(f[len(D):-4], 200, 4 / 30) for f in sorted(glob.glob(D + "series/fond-*.rgb"))]
tot = 0
print("pictures at their true size: rows and columns that are mark rows; first row against last row, agreement over the middle brightness (as it is, mirrored; near 0 or 1 = copy)")
for nm, w, r in PIC:
    if not os.path.exists(D + nm + ".rgb"): print("  not held:", nm); continue
    c = np.fromfile(D + nm + ".rgb", np.uint8).reshape(-1, 3).astype(int); n = int(len(c) * r); c = c[np.minimum(((np.arange(n) + .5) / r).astype(int), len(c) - 1)]; P = c[:n // w * w].reshape(-1, w, 3); R = []
    for way, Q in (("row", P), ("column", P.transpose(1, 0, 2))):
        for i in range(len(Q)):
            m = markrow(Q[i], min(50, Q.shape[1] // 14))
            if m and m[0] >= .95: R.append((way, i + 1) + m)
    tot += sum(P.shape[:2]); a, b = P[0].sum(1), P[-1].sum(1); x, y = a > np.median(a), b > np.median(b); print("  %-22s %4d x %4d mark rows: %d  first/last %.2f %.2f" % (nm, w, len(P), len(R), (x == y).mean(), (x == y[::-1]).mean()), R[:3])
print(tot, "rows and columns")
print("\nstretches of 100 colours or more within 12 of black or white, 20% each, 15 changes or more, in every saved file"); k = 0
for f in sorted(glob.glob(D + "**/*.rgb", recursive=True)):
    c = np.fromfile(f, np.uint8); c = c[:len(c) // 3 * 3].reshape(-1, 3); k += 1; bl = c.max(1) < 13; wh = c.min(1) > 242; ok = np.r_[False, bl | wh, False]; e = np.flatnonzero(np.diff(ok.astype(int)))
    for s, t in zip(e[::2], e[1::2]):
        if t - s < 100: continue
        # black before the first and after the last white mark does not count
        v = np.flatnonzero(wh[s:t]); 
        if len(v) == 0: continue
        u = wh[s + v[0]:s + v[-1] + 1]
        if len(u) >= 100 and .2 <= u.mean() <= .8 and (u[1:] != u[:-1]).sum() >= 15: print("  ", f[len(D):], "from frame", s + v[0] + 1, "length", len(u), "white %.2f" % u.mean(), "changes", (u[1:] != u[:-1]).sum())
print(k, "files")
