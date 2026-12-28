"""HARVEST's top row is 750 pure black or white pixels above black rows, and DEPTH's top row is the same marks at 700 wide. Is it plain text? Tries 5 to 10 bits a
letter, every start, both bit orders, black and white swapped, and with one bit skipped after each letter; scores the share of printable letters
against 300 shufflings of the row's runs."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
import itertools
h = rgb("harvest")[:750].mean(1) > 128; r2 = rgb("harvest")[750:3000].max(); print("rows 2 to 4 brightest value:", r2); print("".join("01"[int(b)] for b in h))
d = np.asarray(Image.open(P + "/sources/community-wiki/docs/DEPTH_composite.png").convert("L"))[0] > 128; i = np.floor((np.arange(700) + .5) * 750 / 700).astype(int); print("DEPTH's 700 marks against HARVEST's 750 squeezed to 700: %.1f%% the same (same amounts of white in random order: %.0f%%)" % (100 * (h[i] == d).mean(), 100 * (h.mean() * d.mean() + (1 - h.mean()) * (1 - d.mean()))))
def score(b):
    best = (0,)
    for n in (7, 8):
        for step in (n, n + 1, n + 2):
            for s in range(step):
                k = np.arange(s, len(b) - n + 1, step); g = b[k[:, None] + np.arange(n)]
                for o in (1, -1):
                    for inv in (0, 1): v = ((g ^ bool(inv))[:, ::o] * 2 ** np.arange(n - 1, -1, -1)).sum(1); q = ((v >= 97) & (v <= 122) | (v == 32)).mean(); best = max(best, (float(q), n, step, s, o, inv))
    return best
t = score(h); print("best share of small letters and spaces: %.2f (bits %d, step %d, start %d, order %d, swapped %d)" % t); r = np.random.default_rng(0); L = [len(list(g)) for _, g in itertools.groupby(h)]; o = []
for _ in range(300):
    a, b = r.permutation(L[::2]), r.permutation(L[1::2]); z = []
    for j in range(len(a)): z += [True] * a[j]; z += [False] * (b[j] if j < len(b) else 0)
    o.append(score(np.array(z))[0])
print("300 shufflings: middle %.2f, 95%% below %.2f, highest %.2f" % (np.median(o), np.percentile(o, 95), max(o)))
x = h - h.mean(); print("likeness to itself, best shifts:", sorted(((round(float((x[k:] * x[:-k]).sum() / (x * x).sum()), 2), k) for k in range(3, 370)), reverse=True)[:5], "(text in 8-bit letters would show 8, 16, 24)")
