"""grid2.py : step 1, second form (CHECKS.txt). Usage as grid.py > grid2.txt"""
from grid import *
def text_fit(tab, c):
    """volume, constant, second of the last t (from 997.3) and misfit, from the known text before the loop alone"""
    y = loop(*c); k = np.arange(int(.05 * FS), int(.235 * FS), 4); t = k / FS; raw = y[k]
    def go(te): X = np.c_[weights(tab, t, te - (M - 1) / R, M) @ TXT, np.ones(len(t))]; q, *_ = np.linalg.lstsq(X, raw, rcond=None); return np.sqrt(((X @ q - raw) ** 2).mean()), q
    te = min((go(e)[0], e) for e in np.arange(.2750, .2770, .0001))[1]; te = minimize_scalar(lambda e: go(e)[0], bounds=(te - .0001, te + .0001), method="bounded", options=dict(xatol=1e-7)).x; m, q = go(te); return q[0], q[1], te, m
def sound(c, tab, a=.24):
    g, h, te, m = text_fit(tab, c); y = loop(*c); b = (np.flatnonzero(abs(y) > 3)[-1] + 1) / FS; k = np.arange(int(a * FS), int(b * FS), 4); return k / FS, (y[k] - h) / g, b, te, (g, h, m)
def steady(B, z, N, ends=1):
    """steady tone in the inner values, `ends` free values at each end. Returns misfit, tone parameters, free values, leftover"""
    k = np.arange(N); inn = slice(ends, N - ends); E = np.c_[B[:, :ends], B[:, N - ends:]]; Bi = B[:, inn]; ki = k[inn]
    def go(T): D = np.c_[Bi.sum(1), Bi @ np.cos(2 * np.pi * ki / (R * T)), Bi @ np.sin(2 * np.pi * ki / (R * T)), E]; q, *_ = np.linalg.lstsq(D, z, rcond=None); return np.sqrt(((D @ q - z) ** 2).mean()), q, D @ q - z
    T = minimize_scalar(lambda T: go(T)[0], bounds=(.01195, .01205), method="bounded", options=dict(xatol=1e-9)).x; m, q, r = go(T); return m, np.r_[q[:3], T], q[3:], r
def rivals(tab, t, z, a, b, T, n):
    best = None
    for s in np.arange(-1.5, 1.501, .05):
        K, W = parts(tab, t, a, T, n, s)
        for N in range(int(np.ceil((b - a) * n / T - s - 1.5)) + 1, int(np.floor((b - a) * n / T - s + 1.5)) + 2):
            Wn = np.where((K >= 0) & (K < N), W, 0.); D = np.c_[np.stack([np.where(K % n == m, Wn, 0).sum(1) for m in range(n)], 1), np.where(K == -1, W, 0).sum(1), np.where(K == N, W, 0).sum(1)]; v, *_ = np.linalg.lstsq(D, z, rcond=None); m = np.sqrt(((D @ v - z) ** 2).mean()); best = min(best, (m, s, N), key=lambda q: q[0]) if best else (m, s, N)
    return best
def free(B, z, p, N, ridge=1e-4): h = tone(p, np.arange(N)); return h + np.linalg.solve(B.T @ B + ridge * np.eye(N), B.T @ (z - B @ h))
if __name__ == "__main__":
    for c in ((0, "rar"), (1, "rar"), (0, "webm"), (1, "webm")):
        tab = table(*c); t, z, b, te, (g, h, mt) = sound(c, tab); print("CLEAN %d %s\n  text before: volume %.4f, constant %+.2f, misfit %.2f; last t of 'stabilit' at %.5f s; the sound ends %.2f values after it" % (*c, g, h, mt, 997.3 + te, (b - te) * R)); out = []
        for N in (125, 126, 127):
            A = weights(tab, t, te - (M - 1) / R, M + N); out.append((*steady(A[:, M:], z - A[:, :M] @ TXT, N), N, A))
        out.sort(key=lambda o: o[0]); m, p, e, r, N, A = out[0]; x0 = te + 1 / R; f = lambda lo, hi: np.sqrt((r[(t >= lo) & (t < hi)] ** 2).mean())
        print("  1b2 steady tone on the 300 grid, %d values (others: %s): misfit %.2f; first 30 ms %.2f, middle %.2f, last 30 ms %.2f; constant %.2f, height %.3f, phase of the second value %.1f deg, round %.5f ms; first value %.1f, last %.1f" % (N, " ".join("%d %.2f" % (o[4], o[0]) for o in out[1:]), m, f(x0, x0 + .03), f(x0 + .06, b - .06), f(b - .03, b), p[0] + 128, np.hypot(p[1], p[2]), np.degrees(2 * np.pi / (R * p[3]) - np.arctan2(p[2], p[1])) % 360, p[3] * 1e3, e[0] + 128, e[1] + 128), flush=True)
        s = t > x0; own = A[:, :M] @ TXT; mm = np.sqrt((r[s] ** 2).mean()); F = {n: rivals(tab, t[s], (z - own)[s], x0, b, p[3], n) for n in (3, 4, 5, 6)}; print("     inside the loop %.2f; rivals" % mm, " ".join("%d: %.2f" % (n, q[0]) for n, q in F.items()), "| best rival %.2f times worse" % (min(q[0] for q in F.values()) / mm), flush=True)
        B = A[:, M:]; v = free(B, z - own, p, N) + 128; d = v - 128 - tone(p, np.arange(N)); md = d[20:-20].std(); fr = abs(v - np.round(v))
        y0 = loop(*c) if False else left(video(*c), 996.8, 998.2, 1); L = 21 * 30 - 21 + 11; long = np.array([ord(ch) for ch in ("...stabilitory...hold" * 30)[:L]], float) - 128; tk = np.arange(int(.15 * FS), int(.77 * FS), 4) / FS; z0 = (y0[(tk * FS).round().astype(int)] - h) / g; A0 = weights(tab, tk, te + .5 - (L - 1) / R, L); un = np.arange(L - 136, L - 10); kn = np.setdiff1d(np.arange(L), un); mu = long[un].mean(); C = A0[:, un]; v0 = mu + np.linalg.solve(C.T @ C + 1e-4 * np.eye(126), C.T @ (z0 - A0[:, kn] @ long[kn] - C @ np.full(126, mu))); e0 = abs(v0 - long[un])
        print("  1c free values: misfit %.2f; within 0.25 of a whole number %.0f%%; known text solved alike: right %.0f%%, within 0.25 %.0f%%, error %.2f" % (np.sqrt(((B @ (v - 128) - z + own) ** 2).mean()), 100 * (fr < .25).mean(), 100 * (e0 < .5).mean(), 100 * (e0 < .25).mean(), np.sqrt((e0 ** 2).mean())))
        print("  1d less the steady tone, scatter of the middle %.2f; values 0 to 13: %s | last 14: %s" % (md, " ".join("%+.2f" % x for x in d[:14]), " ".join("%+.2f" % x for x in d[-14:]))); print("     values 0 to 20:", " ".join("%.1f" % x for x in v[:21]), flush=True)
