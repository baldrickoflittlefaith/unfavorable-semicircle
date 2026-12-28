"""grid.py : is the loop at the end of CLEAN's right channel on the grid of the text before it (300 values a second)? CHECKS.txt, step 1.
Usage, project folder: CLEAN_RAR=folder with YouTube's MP4 files ROUND7_TMP=folder with the pulses (odd_rar.py) python -B analysis/clean-loop/grid.py > analysis/clean-loop/grid.txt"""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", "mp4-copies")]
from loop_free import *; from scipy.optimize import least_squares, curve_fit
TXT = np.array([ord(c) for c in ("...stabilitory...hold" * 12)[:21 * 12 - 21 + 11]], float) - 128; M = len(TXT); R = 300.; NL = 126
def heights(c, a=.24, b=None):
    y = loop(*c); g, h = G[c]; b = b or (np.flatnonzero(abs(y) > 3)[-1] + 1) / FS; k = np.arange(int(a * FS), int(b * FS), 4); return k / FS, (y[k] + 128 - h) / g - 128, b
def weights(tab, t, t0, N):
    """design: value k (0..N-1) at t0 + k / 300"""
    X = (t - t0) * R; k0 = np.floor(X).astype(int); A = np.zeros((len(t), N)); r = np.arange(len(t))
    for j in range(-LAG + 1, LAG):
        K = k0 + j; f = (X - K + LAG) * PH; i = np.floor(f).astype(int); q = f - i; ok = (K >= 0) & (K < N); A[r[ok], K[ok]] += (tab[i] * (1 - q) + tab[i + 1] * q)[ok]
    return A
def place(tab, c):
    """second (from 997.3) of the last t of 'stabilit', from the text alone, 0.05 to 0.26 s"""
    y = loop(*c); g, h = G[c]; k = np.arange(int(.05 * FS), int(.26 * FS), 4); t = k / FS; z = (y[k] + 128 - h) / g - 128; e = np.arange(.5760, .5840, .0001) - .3; best = []
    for te in e:
        A = weights(tab, t[t < .235], te - (M - 1) / R, M); best.append((np.sqrt(((A @ TXT - z[t < .235]) ** 2).mean()), te))
    return min(best)
def tone(p, k): return p[0] + p[1] * np.cos(2 * np.pi * k / (R * p[3])) + p[2] * np.sin(2 * np.pi * k / (R * p[3]))
def one(tab, t, z, te, N):
    A = weights(tab, t, te - (M - 1) / R, M + N); base = A[:, :M] @ TXT; B = A[:, M:]; k = np.arange(N); f = lambda p: base + B @ tone(p, k) - z
    q = min((least_squares(f, (-56, 8.6 * np.cos(a), 8.6 * np.sin(a), .012), x_scale=(1, 1, 1, 1e-5)) for a in (0, 2, 4)), key=lambda q: q.cost); return np.sqrt((q.fun ** 2).mean()), q.x, q.fun
if __name__ == "__main__":
    for c in ((0, "rar"), (1, "rar"), (0, "webm"), (1, "webm")):
        tab = table(c[0], c[1]); print("CLEAN %d %s" % c); mis, te = place(tab, c); t, z, b = heights(c); print("  text before: misfit %.2f, last t of 'stabilit' at %.4f s, sound ends at %.4f s" % (mis, 997.3 + te, 997.3 + b), flush=True)
        y = loop(*c); tt, w, T, cc, r = middle(y, .2795, b); q = y - tones(tt, y, T)[2] @ cc
        for nm, x0, sg in (("start", .2795, 1), ("end", b, -1)):
            u = sg * (tt - x0); s = (u > .006) & (u < .06); f = lambda u, A, B, d, fr: np.exp(-u / d) * (A * np.cos(2 * np.pi * fr * u) + B * np.sin(2 * np.pi * fr * u)); best = None
            for fr in (110, 125, 140, 155, 170, 200, 240):
                try: p, _ = curve_fit(f, u[s], q[s], (2, 2, .02, fr), maxfev=4000); m = np.sqrt(((f(u[s], *p) - q[s]) ** 2).mean()); best = min(best, (m, p[3], p[2]), key=lambda z: z[0]) if best else (m, p[3], p[2])
                except RuntimeError: pass
            print("  1a ripple at the %s: %.1f Hz, dies in %.0f ms, misfit %.2f of %.2f" % (nm, best[1], best[2] * 1e3, best[0], q[s].std()))
        out = []
        for N in range(NL - 3, NL + 4): m, p, res = one(tab, t, z, te, N); out.append((m, N, p, res))
        out.sort(key=lambda o: o[0]); m, N, p, res = out[0]; print("  1b steady tone on the 300 grid: misfit %.2f with %d values (next %.2f with %d); constant %.2f, height %.2f, round %.4f ms; first 30 ms after the join %.2f, last 30 ms %.2f" % (m, N, out[1][0], out[1][1], p[0] + 128, np.hypot(p[1], p[2]), p[3] * 1e3, np.sqrt((res[(t > te) & (t < te + .03)] ** 2).mean()), np.sqrt((res[t > b - .03] ** 2).mean())), flush=True)
        s = t > .2795; F = {n: fits(tab, t[s], z[s], .2795, b, T, n, np.arange(-1.5, 1.501, .05))[0][0] for n in (3, 4, 5, 6)}; mm = np.sqrt((res[s] ** 2).mean()); print("     inside the loop only: %.2f; rivals" % mm, " ".join("%d: %.2f" % f for f in F.items()), "| best rival %.2f times worse" % (min(F.values()) / mm), flush=True)
        A = weights(tab, t, te - (M - 1) / R, M + N); B = A[:, M:]; v = np.linalg.solve(B.T @ B + 1e-4 * np.eye(N), B.T @ (z - A[:, :M] @ TXT)) + 128; d = v - tone(p, np.arange(N)) - 128; fr = abs(v - np.round(v)); md = d[20:-20].std()
        k = np.arange(int(.02 * FS), int(.26 * FS), 4); 
        y0 = left(video(*c), 996.8, 997.6, 1); g, h = G[c]; tk = np.arange(int(.1 * FS), int(.76 * FS), 4) / FS; z0 = (y0[(tk * FS).round().astype(int)] + 128 - h) / g - 128; long = np.array([ord(ch) for ch in ("...stabilitory...hold" * 30)[:21 * 30 - 21 + 11]], float) - 128; L = len(long); A0 = weights(tab, tk, te + .5 - (L - 1) / R, L); un = np.arange(L - 136, L - 10); kn = np.setdiff1d(np.arange(L), un); v0 = np.linalg.solve(A0[:, un].T @ A0[:, un] + 1e-4 * np.eye(len(un)), A0[:, un].T @ (z0 - A0[:, kn] @ long[kn])); e0 = abs(v0 - long[un])
        print("  1c free values: misfit %.2f; within 0.25 of a whole number %.0f%%; known text, 126 values solved alike: right %.0f%%, within 0.25 %.0f%%" % (np.sqrt(((A[:, :M] @ TXT + B @ (v - 128) - z) ** 2).mean()), 100 * (fr < .25).mean(), 100 * (e0 < .5).mean(), 100 * (e0 < .25).mean()))
        print("  1d less the steady tone, scatter of the middle %.2f; first 12: %s | last 12: %s" % (md, " ".join("%+.1f" % x for x in d[:12]), " ".join("%+.1f" % x for x in d[-12:])), flush=True)
