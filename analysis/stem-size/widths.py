"""Measures 0, 1 and 2 of CHECKS.txt.  Run from the project folder: nice python3 -B analysis/stem-size/widths.py NAME..."""
import sys, numpy as np
KNOWN = dict(cullet=960, port=332, run=449)
def load(n): return np.fromfile(f"viewer/composites/one-offs/{n}.rgb", np.uint8).reshape(-1, 3).astype(np.int16)
def unrepeat(P, say=False):
    d = np.abs(np.diff(P, axis=0)).max(1); hit = d > 1; pl = np.arange(len(d)) % 6; k = np.bincount(pl[hit], minlength=6).argmin(); bad = tested = 0
    for a in range(0, len(d), 10000):
        c = np.bincount(pl[a:a + 10000][hit[a:a + 10000]], minlength=6)
        if c.sum() >= 30: tested += 1; bad += c[k] > c.min()
    if say: print(f"  changes by place in six {np.bincount(pl[hit], minlength=6).tolist()}, repeats at place {k}; blocks of 10,000 that could be judged {tested}, with another place emptier {bad}")
    return P[np.r_[True, pl != k]]
def edges(Q):
    d = np.abs(np.diff(Q, axis=0)).max(1); T = max(3, np.percentile(d, 95)); return np.flatnonzero(d > T) + 1, T
def columns(e, W, chunk=10007):
    odd = (e // chunk) % 2 == 1; t = 0
    for a, b in ((e[odd], e[~odd]), (e[~odd], e[odd])):
        h = np.bincount(a % W, minlength=W) + .5; t += np.log2(h[b % W] / h.sum() * W).sum()
    return t / len(e)
def link(Q, longest=2000, hp=40):
    y = Q.astype(float); c = np.cumsum(np.pad(y, ((hp + 1, hp), (0, 0)), mode="edge"), 0); y = y - (c[2 * hp + 1:] - c[:-2 * hp - 1]) / (2 * hp + 1); y -= y.mean(0); n = len(y); m = 1 << int(n + longest).bit_length()
    return sum(np.fft.irfft(np.abs(np.fft.rfft(y[:, i], m)) ** 2, m)[:longest + 1] / (y[:, i] ** 2).sum() for i in range(3)) / 3
if __name__ == "__main__":
    for n in sys.argv[1:]:
        print(n.upper()); Q = unrepeat(load(n), True); e, T = edges(Q); print(f"  {len(Q)} pixels, {len(e)} edges over {T:g} levels")
        for lab, x in (("whole", e), ("first half", e[e < len(Q) // 2]), ("second half", e[e >= len(Q) // 2])):
            s = np.array([columns(x, W) for W in range(20, 2001)]); o = np.argsort(-s)[:8]; print(f"  held-out columns, {lab}: " + ", ".join(f"{i + 20} ({s[i]:.3f})" for i in o) + f"; middle of all {np.median(s):.3f}")
            if lab == "whole": S = s
        r = link(Q); pk = [w for w in range(21, 2000) if r[w] > r[w - 1] and r[w] > r[w + 1]]; pk.sort(key=lambda w: -r[w]); print("  row link, highest peaks: " + ", ".join(f"{w} ({r[w]:.3f}, beside {max(r[w-1], r[w+1]):.3f})" for w in pk[:8]))
        for W in ([KNOWN[n]] if n in KNOWN else [80, 160, 240, 320, 400, 480, 560, 640, 720, 800, 960, 1000, 1200, 1280, 1600]):
            print(f"  at {W}: columns {S[W-20]:.3f}, link {r[W]:.3f}; divisors and multiples: " + ", ".join(f"{w} {S[w-20]:.3f}/{r[w]:.3f}" for w in [W // k for k in range(2, 13) if W % k == 0 and W // k >= 20] + [W * k for k in range(2, 6) if W * k <= 2000]))
