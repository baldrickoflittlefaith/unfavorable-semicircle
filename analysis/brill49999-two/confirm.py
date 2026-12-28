"""confirm.py WORK LIBRARY.dll : 05:06 of CHECKS.txt. Further passages of jfxwebkit.dll in the long BRILL 49999, second by second; right side, average of both copies."""
import sys, numpy as np
A = sys.argv; sys.argv = ["x", A[1] + "/v/a.f32", A[2], "/dev/null", "plain", "5000"]; from unexplained import read, F
B = F.astype(float); D = np.diff(B); T = B[:len(B) // 64 * 64].reshape(-1, 64)[:, ::-1].ravel(); DT = np.diff(T); rg = np.random.default_rng(2); N = 5000; RP = rg.integers(0, len(D) - N - 9, 1000)
R0 = np.array([D[p:p + N] for p in RP], "f4"); R0 /= np.sqrt((R0 ** 2).sum(1) + N * 100.)[:, None]
def lk(x, D, p): d = D[p:p + N]; return float(d @ x / np.sqrt((x @ x) * max(d @ d, N * 100.)))
L = [(20662511, 832, 844, -1), (21351830, 844, 864, -1), (21528076, 580, 616, -1), (21739572, 668, 676, -1), (22440290, 245, 277, -1), (22839781, 209, 233, -1), (22941612, 201, 209, -1), (24167853, 1191, 1199, -1), (25757985, 1235, 1255, -1), (15215228, 616, 628, 1)]
fm = lambda t: "%d:%02d" % (t // 60, t % 60); tot = set()
for C, a, b, s in L:
    def sc(t, D_, ph, k=0): x = read(1, t, 5000, 1.0, ph)[:N][::s] * s; return x, lk(x, D_, (C + 5000 * t if s > 0 else C - 5000 * (t + 1)) + k)
    k0, ph = max(((k, p) for k in range(-3, 4) for p in (0, .25, .5, .75)), key=lambda q: np.mean([sc(t, D, q[1], q[0])[1] for t in range(a, b, 2)]))
    def heard(t, D_):
        x, z = sc(t, D_, ph, k0); side = max(sc(t, D_, ph, k0 + k)[1] for k in (-3, -2, -1, 1, 2, 3)); return z > side and z > (R0 @ (x / np.sqrt(x @ x))).max(), z
    r = [heard(t, D) for t in range(a, b)]; w = [heard(t, DT)[0] for t in range(a, b)]; lo, hi = a, b; miss = 0; t = a - 1
    while miss < 3 and t > 190: g = heard(t, D)[0]; miss = 0 if g else miss + 1; lo = t if g else lo; t -= 1
    miss = 0; t = b
    while miss < 3 and t < 1318: g = heard(t, D)[0]; miss = 0 if g else miss + 1; hi = t + 1 if g else hi; t += 1
    ok = np.mean([x[0] for x in r]) >= .8 and np.mean(w) <= .1; H = [t for t in range(lo, hi) if heard(t, D)[0]]; tot |= set(H) if ok else set()
    print(f"{fm(a)}-{fm(b)} {'forwards ' if s > 0 else 'backwards'} constant {C + k0}, phase {ph}: heard {sum(x[0] for x in r)} of {len(r)} s, likeness {np.median([x[1] for x in r]):.2f}; turned {sum(w)}; {'CONFIRMED' if ok else 'not confirmed'}; runs {fm(lo)} to {fm(hi)} ({len(H)} of {hi - lo} s), bytes {(C + 5000 * lo) if s > 0 else C - 5000 * hi} to {(C + 5000 * hi) if s > 0 else C - 5000 * lo}", flush=True)
