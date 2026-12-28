"""subtract.py BROAD.npy FOLDER COVER.tsv OUT.tsv : step 1. The known file fitted (level, offset, shift) in windows of 0.5 s and taken away."""
import sys; from common import *
x = np.load(sys.argv[1], mmap_mode="r"); F = load(sys.argv[2]); n = FS//2; out = open(sys.argv[4], "w"); S = []; C = []; print("row from to file | windows, median: share left, level, offset, shift from the row's line | share left with the file 200 bytes on")
for a, b, f, p0, p1, l in rows(sys.argv[3]):
    v = []
    for t in np.arange(a, b-.5+1e-6, .5):
        y, t = wave(x, t, n); q = p0+(t-a)*(p1-p0)/(b-a); q1, _ = place(F[f], y, q); c, r, s = fit([lay(F[f], q1, n)[0]], y); q2, _ = place(F[f], y, q+200); _, _, s2 = fit([lay(F[f], q2, n)[0]], y); v.append((t, q1, s, c[0], c[1], s2, q1-q)); out.write("%.4f\t%s\t%.2f\t%.4f\t%.4f\t%.2f\t%.4f\n" % (t, f, q1, s, c[0], c[1], s2))
    v = np.array(v); S += list(v[:, 2]); C += list(v[:, 5]); m = np.median(v, 0); print("%8.2f %8.2f %-32s | %3d %.3f %.3f %7.1f %5.2f | %.3f" % (a, b, f, len(v), m[2], m[3], m[4], m[6], m[5]), flush=True)
print("ALL: %d windows, share left median %.3f, tenths %s; control %.3f, tenths %s" % (len(S), np.median(S), np.quantile(S, np.arange(.1, 1, .1)).round(3), np.median(C), np.quantile(C, [.1, .5, .9]).round(3)))
b1, b2 = F["coreDLL"], F["System.WindowsDLL"]; g = np.random.default_rng(1)   # control 2
for i in range(8):
    q, w = g.uniform(5e5, 5e6), g.uniform(3e5, 1.5e6); y = lay(b1, q, n)[0]+.5*lay(b2, w, n)[0]; y = ((y-128)/128*16384).round().clamp(-32768, 32767)/16384*128+128; q1, _ = place(b1, y, q+g.uniform(-8, 8)); c, r, s = fit([lay(b1, q1, n)[0]], y); w1, k = place(b2, r, w+g.uniform(-8, 8)); c2, _, s2 = fit([lay(b1, q1, n)[0], lay(b2, w1, n)[0]], y); print("made sum %d: place off by %.2f, remainder's likeness with the second file %.3f, levels %.3f %.3f, share left %.5f" % (i, q1-q, k, c2[0], c2[1], s2))
