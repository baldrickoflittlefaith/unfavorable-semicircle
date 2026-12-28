"""JALVINSACH, the rows below 44 once more, with the settings that the first attempt (jalvinsach_by_hand.py) lacked and that the page now gives.
A pixel is dark (under 50), dim (50 to 177) or bright. Grid columns and rows are left out. Each row is placed, from 25 to the left to 25 to the right, where the other rows predict it best:
their three shares, weighted by exp(-d*d/200) for a row d rows away and smoothed by a bell curve of 6 pixels. Rows 2 to 44 stay at their known places. Rows in random order, 40 rounds.
python -B jalvinsach_rows_by_hand.py jal.rgb put_back2.txt"""
import sys
import numpy as np
m = np.fromfile(sys.argv[1], np.uint8).reshape(250, 1000, 3).max(2).astype(int)[1:]; ours = np.array([int(v) for v in open(sys.argv[2]).read().split('shifts of rows 2 to 250: [')[1].split(']')[0].split(',')])
use = np.ones((249, 1000), bool); use[:, 6::12] = False; use[5::12] = False; C = np.stack([m < 50, (m >= 50) & (m <= 177), m > 177]) & use; lit = C[1] | C[2]
f = np.fft.rfftfreq(1000); bell = np.exp(-2 * (np.pi * f * 6) ** 2); soft = lambda v: np.fft.irfft(np.fft.rfft(v) * bell, 1000); w = np.exp(-(np.arange(249)[:, None] - np.arange(249)) ** 2 / 200.); np.fill_diagonal(w, 0); S = np.arange(-25, 26)
def fit(C, free, start, seed, rounds=40):
    g = np.random.default_rng(seed); s = start.copy(); s[free] = g.integers(-25, 26, len(free)); base = C.sum((1, 2)) / C.sum(); F = np.fft.rfft(C.astype(float)); roll = lambda r: soft(np.roll(C[:, r], -s[r], 1).astype(float)); Z = np.stack([roll(r) for r in range(249)], 1)
    for k in range(rounds):
        heat = max(0, 2.5 * (1 - 1.6 * k / rounds)); total = 0
        for r in g.permutation(free):
            p = np.maximum(w[r] @ Z, 0) + 1.5 * base[:, None]; l = np.fft.irfft((np.conj(np.fft.rfft(np.log(p / p.sum(0)))) * F[:, r]).sum(0), 1000)[S % 1000]; i = int((l + heat * g.gumbel(size=51)).argmax()); total += l[i]
            if S[i] != s[r]: s[r] = S[i]; Z[:, r] = roll(r)
    return total, s
near = lambda a, b: 100 * np.mean(abs(a - b) <= 4); low = np.array([r for r in range(43, 249) if use[r].any()]); rng = np.random.default_rng(5); runs = [fit(C, low, ours, k) for k in range(4)]; best = max(runs, key=lambda q: q[0])[1]
print('against the amounts of the project, within 4 pixels: %.0f%% of %d rows; its amounts in 1,000 random orders at most %.0f%%' % (near(best[low], ours[low]), len(low), max(near(best[low], rng.permutation(ours[low])) for _ in range(1000))), '| two beginnings of this program with each other: %.0f%%' % near(runs[0][1][low], runs[1][1][low]))
for k in (0, 1): hid = np.array([r for r in range(k, 43, 2) if use[r].any()]); e = max((fit(C, np.r_[hid, low], ours, q) for q in range(3)), key=lambda q: q[0])[1]; print('every second row of rows 2 to 44 hidden, from row %d: back within 4 pixels %.0f%% of %d' % (k + 2, near(e[hid], ours[hid]), len(hid)))
mid = lambda r: 75.1 + 1.258 * r - .0016 * r * r
def density(L, s):
    n, d = np.zeros(240), np.zeros(240)
    for r in low: x = np.round(np.arange(1000) + 1 - s[r] - mid(r + 2)).astype(int); k = (abs(x) < 120) & use[r]; np.add.at(n, x[k] + 120, L[r][k]); np.add.at(d, x[k] + 120, use[r][k])
    d = 100 * n / np.maximum(d, 1); return [round(float(d[120 + a:121 + b].mean()), 1) for a, b in ((-60, -35), (-10, 10), (35, 60))]
half = np.random.default_rng(9).random((249, 1000)) < .5; A = C & half; s = max((fit(A, low, ours, q) for q in range(3)), key=lambda q: q[0])[1]; rest = lit & ~half
print('amounts from one half of the pixels, dots in 100 pixels of the other half: left band, streak, right band'); [print('  %-16s' % t, [round(2 * v, 1) for v in density(rest, a)]) for t, a in (('as sent', 0 * ours), ('moved back', s), ('in random order', np.r_[ours[:43], rng.permutation(s[43:])]))]
def border(L, r, sign, last):
    c = int(round(mid(r + 2))) - 1; k = c + sign * np.arange(70, 0, -1); v = L[r][k][use[r][k]]; t = np.cumsum(v); score = [(t[e - 1] - t[e - 18]) * np.log(.02 / .28) + (17 - t[e - 1] + t[e - 18]) * np.log(.98 / .72) for e in range(18, len(v))]; return -sign * (max(i for i, q in enumerate(score) if q >= max(score) - 1e-9) if last else int(np.argmax(score)))
slow = lambda v: v - np.convolve(np.pad(v, 10, 'reflect'), np.ones(21) / 21, 'valid')
for last in (True, False): b = np.array([[border(lit, r, sign, last) for sign in (-1, 1)] for r in low], float); u, v = slow(b[:, 0]), slow(b[:, 1]); print('left and right border of the streak, rows 45 to 250, each the emptiest 17 places on its side, %s among equals: likeness of their movements %.2f; 2,000 random orders at most %.2f' % ('nearest the streak' if last else 'furthest from it', np.corrcoef(u, v)[0, 1], max(np.corrcoef(u, rng.permutation(v))[0, 1] for _ in range(2000))))
