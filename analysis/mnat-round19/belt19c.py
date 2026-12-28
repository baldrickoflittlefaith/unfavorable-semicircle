"""Test 3c of CHECKS.txt.   PY -B belt19c.py [FOLDER_WITH_THE_SECOND_COPY] > belt19c.txt"""
from belt19 import *
BL, BH = (100, 1000), (5000, 15000); L = 4.54526
def band(x, b): return sosfiltfilt(butter(6, b, "bandpass", fs=R, output="sos"), x)
def ends(i, d):
    w = dec(d + "/⊕BELT %d.mp4" % i); return w[:75 * R].astype(float), w[-75 * R:].astype(float)
def near(q, x, t, w=.004):
    a = int((t - w) * R); y = x[max(0, a):a + len(q) + int(2 * w * R)]; return float(slide(q, y).max()) if a >= 0 and len(y) > len(q) else np.nan
def votes(name, rows, mod, first=1):
    rows = np.array(rows); m = np.nanmean(rows, 0); r = [(np.arange(rows.shape[1]) + first) % mod == j for j in range(mod)]; v = np.bincount([int(np.argmax([np.nanmean(q[z]) for z in r])) for q in rows], minlength=mod)
    print("    %-22s mean by k from %d: %s | votes for remainder 0 to %d: %s of %d" % (name, first, " ".join("%.3f" % u for u in m), mod - 1, v.tolist(), len(rows)), flush=True)
if __name__ == "__main__":
    for d, ov in [(folder, .0552)] + ([(sys.argv[2], .1249)] if len(sys.argv) > 2 else []):
        E = {i: ends(i, d) for i in (4, 14, 15)}; print("\n3c. COPY:", "YouTube's MP4 held as files" if d == folder else "MP4 of the 2023 archive"); A, B = E[14][1], E[15][0]; T = len(A) / R; sides = (0, 1) if np.abs(A[:, 0] - A[:, 1]).max() > 1e-3 else (0,)
        if d != folder: q = band(B[int(.3 * R):int(3.3 * R), 0], BL); x = band(A[-9 * R:, 0], BL); k, v, s = best(q, x); print("  overlap less whole loops in this copy: %.1f ms (likeness %.2f)" % (((9 * R - k) / R + .3) % L * 1000, v)); ov = ((9 * R - k) / R + .3) % L
        for b, n, mod in ((BL, "100 to 1,000 Hz", 4), (BH, "5,000 to 15,000 Hz", 3)):
            a, y = [band(A[:, c], b) for c in sides], [band(B[:, c], b) for c in sides]; print("  " + n)
            votes("within 14", [[near(a[c][int((T - 1.2 - t) * R):int((T - .2 - t) * R)], a[c], T - 1.2 - t - k * L) for k in range(1, 7)] for c in range(len(sides)) for t in np.arange(12) * .95], mod)
            r = []
            for c in range(len(sides)):
                for t in .3 + np.arange(12) * .95:
                    r.append([near(y[c][int(t * R):int((t + 1) * R)], a[c], T - ov + t - k * L) for k in range(1, 9)])
            votes("14 to 15", r, mod)
        print("  OVERLAP OF n LOOPS: likeness of 15 with 14, second by second (left, all pitches 100 to 15,000 Hz)"); a, y = band(A[:, 0], (100, 15000)), band(B[:, 0], (100, 15000))
        for n in range(1, 9): e = n * L + ov; print("    n = %d (%.2f s): %s" % (n, e, " ".join("%.2f" % near(y[int(t * R):int((t + 1) * R)], a, T - e + t) for t in np.arange(.1, e - 1.1, 1.))), flush=True)
        A, B = E[4][1], E[14][0]; print("  4 to 14: the last loop of 4 laid on the loops of 14 after it")
        for b, n, mod in ((BL, "100 to 1,000 Hz", 4), (BH, "5,000 to 15,000 Hz", 3)):
            a, y = [band(A[:, c], b) for c in sides], [band(B[:, c], b) for c in sides]; votes(n, [[near(a[c][int((T - ov - t) * R):int((T - ov - t + 1) * R)], y[c], k * L - t) for k in range(1, 10)] for c in range(len(sides)) for t in (1.1, 1.6, 2.1, 2.6, 3.1, 3.6, 4.1)], mod)
