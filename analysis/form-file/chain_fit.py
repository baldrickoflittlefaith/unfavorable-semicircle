"""V1 again, with the end of the set fitted. python3 -B chain_fit.py FORM2.npy"""
import sys, numpy as np
x = np.load(sys.argv[1], mmap_mode="r")[0]; E0 = 27757360; n = 46; SZ = (128, 64, 32, 16, 8, 4)
lo = E0 - 8300000; X = np.asarray(x[lo:E0 + 200000], np.float64); t = np.exp(-2j * np.pi * np.arange(len(X)) / 8); c = np.concatenate([[0], np.cumsum(X * t)])
r = lambda u, v: float(np.corrcoef(np.ravel(u), np.ravel(v))[0, 1])
def rows(E, w):          # strength of the empty pattern, row by row: 46 x w
    a = E - n * 8 * sum(v * v for v in SZ if v >= w) - lo; i = a + np.arange(n * w + 1) * w * 8; return np.minimum(np.abs(np.diff(c[i])) / (w * 8) / .6, 1).reshape(n, w)
h = lambda p: p.reshape(n, -1, 2).mean(2)
D = range(-4096, 4097, 64); R = {w: [r(h(rows(E0 + d, w)), rows(E0 + d, w // 2)) for d in D] for w in SZ[:4]}
fit = np.array(R[128]) + np.array(R[64]); d = D[int(fit.argmax())]; print("end fitted on 128/64 and 64/32: %d (%+d), r %.3f and %.3f" % (E0 + d, d, R[128][int(fit.argmax())], R[64][int(fit.argmax())]))
for w in SZ[:4]: k = int(np.argmax(R[w])); print("%3d/%-3d best on its own at %+d (r %.3f); at the fitted end r %.3f; middle of all ends %.3f" % (w, w // 2, D[k], R[w][k], R[w][int(fit.argmax())], np.median(R[w])))
E = E0 + d
for w in SZ[:4]:
    A, B = h(rows(E, w)), rows(E, w // 2); s = {k: r(A[max(0, -k):n - max(0, k)], B[max(0, k):n - max(0, -k)]) for k in range(-10, 11)}; q = sorted(s, key=s.get, reverse=True)
    print("%3d/%-3d picture shift: %d (r %.3f), then %d (%.3f); upside down %.3f" % (w, w // 2, q[0], s[q[0]], q[1], s[q[1]], r(A, B[:, ::-1])))
print("starts:", {w: E - n * 8 * sum(v * v for v in SZ if v >= w) for w in SZ})
