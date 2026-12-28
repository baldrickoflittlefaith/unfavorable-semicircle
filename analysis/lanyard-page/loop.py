"""LANYARD: 80 frames or 1.9 seconds? Tests 11 to 13 of CHECKS.txt. From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/lanyard-page/loop.py MP4 > analysis/lanyard-page/loop.txt"""
import sys; sys.path.insert(0, "analysis/lanyard-page")
from course import *
def by(E, L, use=None): i = np.arange(len(E) - L); i = i if use is None else i[use(i, i + L)]; return float(E[i, i + L].mean())
def at(c, L): k = int(L); return c[k] * (1 - L + k) + c[k + 1] * (L - k)
def fit(c, h, q):
    c = c - np.polyval(np.polyfit(h, c, 2), h); z = np.array([-(c * np.cos(2 * np.pi * h / v)).mean() for v in q]); return q[z.argmax()], z.max()
if __name__ == "__main__":
    b, K = pictures(sys.argv[1]); a = frames(FILE).astype(np.float32).mean(3); P = b[K]
    print("11. FRAMES: average excess by distance (lower = more alike)")
    for n, Q in (("archive", b[14:]), ("player's copy", a[14:])):
        E = excess(Q); c = {L: by(E, L) for L in range(5, 301)}; low = [L for L in range(9, 293) if c[L] == min(c[m] for m in range(L - 8, L + 9) if m in c)]
        print(f"  {n}: at 80, 160, 240: {[round(c[L], 2) for L in (80, 160, 240)]}; lowest within 8 of each: {[min((c[m], m) for m in range(L - 8, L + 9))[1] for L in (80, 160, 240)]}")
        print("    lowest within 8 frames on both sides:", [(L, round(c[L], 2)) for L in low]); m = [28.875 * k for k in range(1, 9)]; print("    multiples of 28.875:", [(round(v, 1), min((c[int(v) + e], int(v) + e) for e in range(-4, 6))[1]) for v in m]); o = sorted(c, key=c.get)
        print("    the ten lowest of all from 20 frames on:", [(L, round(c[L], 2)) for L in o if L >= 20][:10], "| place of 80 among them:", [L for L in o if L >= 20].index(80) + 1, "of", len([L for L in o if L >= 20]))
        if n != "archive":
            whole = np.array([75, 80, 155, 160, 235, 240, 315, 320, 395, 400]) - 14; near = lambda i, j: ~np.isin(i, (whole[:, None] + np.arange(6)).ravel()) & ~np.isin(j, (whole[:, None] + np.arange(6)).ravel()); print("    at 80 without the whole pictures and the 5 after:", round(by(E, 80, near), 2), "| only them:", round(by(E, 80, lambda i, j: ~near(i, j)), 2))
    E = excess(P); n = len(P); c = np.array([0] + [by(E, L) for L in range(1, 200)]); print("\n    PICTURES, repeats removed: 80 frames = 53.33 pictures:", round(at(c, 53.33), 2), "| 53, 54:", c[53:55].round(2), "| 57, 58:", c[57:59].round(2), "| 77:", round(c[77], 2), "| 106.7, 160:", round(at(c, 106.67), 2), round(c[160], 2))
    print("\n12. THE TWO PERIODS, pictures of 0.1 s"); q1, q2 = np.arange(16, 22, .01), np.arange(3.4, 4.3, .002)
    ph = lambda per: (np.arange(n) / per)
    for s, t in ((98, 258), (0, 97), (194, 291)):
        e = E[s:t, s:t]; m = t - s; h = np.arange(5, min(m - 20, 125)); D = [np.diagonal(e, L) for L in h]; g = lambda w: np.array([np.average(d, weights=w[:len(d)] * w[len(w) - len(d):]) for d in D]); w = np.ones(m); c0 = g(w); s1, z1 = fit(c0, h, q1); s2, z2 = fit(c0, h, q2); B = []
        for _ in range(300):
            u = np.bincount(rng.integers(0, m // 20 + 1, m // 20 + 1), minlength=m // 20 + 1).astype(float) + 1e-6; w = np.repeat(u, 20)[:m]; cc = g(w); B.append((fit(cc, h, q1)[0], fit(cc, h, q2)[0]))
        B = np.array(B); lo = lambda v: [round(float(x), 3) for x in np.percentile(v, (2.5, 97.5))]; r = []
        for _ in range(500):
            o = np.arange(m); k = np.floor((np.arange(m) / s1 % 1) * 20).astype(int)
            for j in range(20): i = np.flatnonzero(k == j); o[i] = rng.permutation(i)
            x = e[np.ix_(o, o)]; r.append(fit(np.array([np.diagonal(x, L).mean() for L in h]), h, q2)[1])
        print(f"  pictures {s} to {t - 1}: slow {s1:.2f} {lo(B[:, 0])}, strength {z1:.2f} | fast {s2:.3f} {lo(B[:, 1])}, strength {z2:.2f}, random orders within the slow cycle: 99% under {np.quantile(r, .99):.2f}, most {max(r):.2f} | slow / fast {s1 / s2:.3f} {lo(B[:, 0] / B[:, 1])}")
    d77 = np.abs(P[98:181] - P[175:258]).mean((1, 2)); W = np.array([80, 160, 240, 320, 400]); y = np.abs(a[W] - b[W]).mean((1, 2)); print("\n13. SAME PICTURES? 77 apart: middle", np.median(d77).round(1), "lowest", d77.min().round(1), "| same frame in both copies at 80, 160 ...:", y.round(1), "| neighbouring pictures:", np.abs(np.diff(P, axis=0)).mean().round(1))
    print("    nearest picture of the archive's copy to each of these whole pictures (frames):", [int(np.abs(b[14:] - a[k]).mean((1, 2)).argmin() + 14) for k in W])
    lum = np.abs(np.median(np.abs(P[98:181] - P[175:258]), 0)); print("    share of the picture's area where the middle difference 77 apart is under 3 levels:", round(float((lum < 3).mean()), 3))
