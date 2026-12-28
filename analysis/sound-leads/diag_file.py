"""Question 2, step 1b: do rows of sides return exactly, as in a computer file?   PY -B diag_file.py WORK > diag_file.txt"""
import sys, numpy as np, collections
sys.argv = sys.argv[:2] + ["none"]
from diag_search import dec, sides, slow, P, R
SC = P / "one-offs/second-channel"
def longest(b, skip=64):            # longest exact return of a row that has at least 1 change in 8 values and no period up to 12
    s = np.packbits(b).tobytes() if 0 else "".join("#" if v else "." for v in b); n = len(s); L = 32; d = collections.defaultdict(list); best = []
    for i in range(n - L):
        q = s[i:i + L]; c = q.count("#.")
        if c >= 3 and all(sum(q[j] != q[j + k] for j in range(L - k)) > 3 for k in range(1, 13)): d[q].append(i)
    done = set()
    for v in d.values():
        for x in range(len(v)):
            for y in range(x + 1, min(len(v), x + 40)):
                i, j = v[x], v[y]
                if j - i < skip or (j - i, i // 100) in done: continue
                while i > 0 and s[i - 1] == s[j - 1]: i -= 1; j -= 1
                m = 0
                while j + m < n and s[i + m] == s[j + m]: m += 1
                done |= {(j - i, z) for z in range(i // 100, (i + m) // 100 + 1)}; r = s[i:i + m]; best.append((r.count("#.") + r.count(".#"), m, i, j))
    best.sort(reverse=True); return best[:6], len(best)
def line(n, b): r, k = longest(b); print("%-34s %6d sides, %5.1f%% high, %5d changes; returns %4d; longest by changes (changes, length, first place, second place): %s" % (n, len(b), 100 * b.mean(), (b[1:] != b[:-1]).sum(), k, r), flush=True)
x = dec(next(SC.glob("*DIAGONAL*")), 44100, 1, "-t", "212")[0][441:int(210.02 * 44100)]; b, ph = sides(x, 44100); line("DIAGONAL", b)
g = np.random.default_rng(5); T = 44100 / R; q = x > 0; w = q[((np.arange(int(len(x) / T / 1.01) - 1) + .5) * T * 1.01).astype(int)]; line("DIAGONAL, clock wrong by 1%", w); k = len(b) // 200; line("DIAGONAL, blocks of 200 mixed", b[:k * 200].reshape(-1, 200)[g.permutation(k)].ravel()[1:])
for n, f, s in (("SQEN", "SQEN.mp4", 5), ("WINGSET", "WINGSET-AFsdkATR-Jk.webm", 20), ("LANYARD", "♐LANYARD-s-H9-8YWU9c.mp4", 10), ("LOVE", "LOVE-y7FTAXLzWzg.webm", 40), ("HULL (a file)", "♐HULL-td2T8X1V8P4.webm", 10)):
    y = slow(dec(SC / f, 44100, 1, "-ss", str(s), "-t", "3.82")[0].astype("f8")); line("%s, treated alike" % n, sides(y, 44100)[0])
# period of the stretches ##.
t = np.flatnonzero(q[1:] != q[:-1]); t = t + x[t] / (x[t] - x[t + 1]); a = t[::2] / T if not q[0] else t[1::2] / T; o = np.abs(np.diff(a) - 3) < .15; e = np.flatnonzero(np.diff(np.r_[0, o, 0])); L = [(j - i, np.polyfit(np.arange(j - i + 1), a[i:j + 1], 1)[0]) for i, j in zip(e[::2], e[1::2]) if j - i >= 25]; print("stretches of 25 or more turns with a period near 3 ticks: %d; their periods (turns, ticks): %s; weighted mean %.4f" % (len(L), [(int(i), round(float(p), 4)) for i, p in L], sum(i * p for i, p in L) / sum(i for i, p in L)))
print("the last three records:", [(round(float(v), 2)) for v in a if v > 155100])
