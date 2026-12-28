"""TEST T of CHECKS.txt: the first package's rows of 68 as read from BRILL 49999 and as read from the noise of 150399 (fa8ce465).
The noise is A-law: a single height cannot be turned into its byte (0 and 255 lie near the middle), so its rows are fitted with season 15's own program (analysis/season15/files/exports.py), which knows the blur.
usage, from the project folder: tables.py NOISE.pkl WORK"""
import sys, pickle, io, contextlib, numpy as np
noise, W = sys.argv[1:3]; E = 4592 + 52 * 28
sys.argv = ["analysis/season15/files/exports.py", noise, "fa8ce465", str(E), "8"]; X = {"__file__": sys.argv[0], "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()): exec(open(sys.argv[0]).read(), X)
fit, VAR, near = X["fit"], X["VAR"], X["near"]
sys.argv = [sys.argv[0], noise, W, "-"]; sys.path.insert(0, "analysis/brill49999-package"); sys.dont_write_bytecode = True
import waves as Q
v = Q.v; R, g, on = pickle.load(open(W + "/waves.pkl", "rb"))["fa8ce465", "alaw", 0]
print("start of file values, block by block:", {int(k): sum(r[3] == k for r in on) for k in sorted(set(r[3] for r in on))})
res = [fit(E + 68 * k, 4) for k in range(0, 260, 4)]; print("remainder of the fit, 4 rows at a time:", " ".join("%.0f" % r for r in res))
bad = next(k for k, r in enumerate(res) if r > 3 * np.median(res[:20])); n = 4 * (bad - 1)
while fit(E + 68 * n, 1) < 3 * np.median(res[:20]) and n < 4 * bad + 4: n += 1
s, u = fit(E, n, True); C = np.array([[near(x) for x in r] for r in u]).astype(float); B = v[g + E:g + E + 68 * n].reshape(n, 68); rng = np.random.default_rng(2)
print(f"export rows in the noise: {n}, remainder {s:.1f}; in BRILL 49999 from 0:{Q.start + (g + E) / 2400:.3f} to 0:{Q.start + (g + E + 68 * n) / 2400:.3f}")
r = lambda p, q: float(np.corrcoef(p, q)[0, 1])
for nm, k in (("class", 0), ("outer", 8), ("name", 12), ("size", 24), ("size", 25), ("offset", 28), ("offset", 29), ("offset", 30)):
    c = C[:, VAR.index(k)]; b = B[:, k]; t = r(c, b); sh = max(r(c[rng.permutation(n)], b) for _ in range(1000)); lag = max(max(r(c[j:], b[:n - j]), r(c[:n - j], b[j:])) for j in range(1, 40))
    print(f"{nm:7s} byte {k:2d}: correlation {t:.3f}; 1,000 shuffled orders, highest {sh:.3f}; upside down {r(c[::-1], b):.3f}; moved by 1 to 39 rows, highest {lag:.3f}; median difference {np.median(abs(c - b)):.0f}  {'PASS' if t > sh else 'FAIL'}")
size = C[:, VAR.index(24)] + 256 * C[:, VAR.index(25)]; off = C[:, VAR.index(28)] + 256 * C[:, VAR.index(29)] + 65536 * C[:, VAR.index(30)]; e = off[1:] - off[:-1] - size[:-1]
print("offset + size = next offset, in the noise:", int((abs(e) <= 3).sum()), "of", n - 1, "rows within 3 (the last byte of size and offset has a small error)")
print("first rows (class, outer, name, size, offset):", [(int(a[0]) - 256, int(a[VAR.index(8)]), int(a[VAR.index(12)]), int(q), int(o)) for a, q, o in zip(C[:5], size, off)]); print("last rows:", [(int(q), int(o)) for q, o in zip(size[-4:], off[-4:])])
np.savez(W + "/fa8_exports.npz", C=C, B=B, size=size, off=off, n=n, g=g, E=E)
