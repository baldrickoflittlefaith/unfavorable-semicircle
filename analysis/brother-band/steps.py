"""How the lines near 45 degrees step: lit pixels joined by single diagonal steps (row + 1, column - 1), and how often a chain moves on to the next diagonal.   ... steps.py PICTURE"""
from common import *
f = open(OUT + "steps.txt", "w")
def say(*a): print(*a); print(*a, file=f)
def chains(l):       # runs along a diagonal without a gap; the picture is taken as a tile
    q = np.stack([l[np.arange(512), (k - np.arange(512)) % 512] for k in range(512)]); out = []      # one row for each diagonal row + column = k
    for k, a in enumerate(q):
        if a.all() or not a.any(): continue
        s = int(np.argmin(a)); a = np.roll(a, -s); d = np.diff(np.r_[0, a.astype(int), 0])
        out += [(k, (i + s) % 512, j - i) for i, j in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0])]
    return out
rng = np.random.default_rng(3); T = {"rising /": lit, "falling \\": lit[:, ::-1]}
for n, l in T.items():
    c = np.array([q[2] for q in chains(l)]); s = l.copy()
    for i in range(0, 512, 8):
        for j in range(0, 512, 8): s[i:i+8, j:j+8] = rng.permutation(s[i:i+8, j:j+8].ravel()).reshape(8, 8)
    e = np.array([q[2] for q in chains(s)]); say(f"{n}: unbroken exact diagonals of at least 8, 12, 16, 24, 32 pixels: {[int((c >= k).sum()) for k in (8, 12, 16, 24, 32)]}, longest {c.max()}; pixels shuffled in blocks of 8: {[int((e >= k).sum()) for k in (8, 12, 16, 24, 32)]}, longest {e.max()}")
# after an exact run of 12 or more ends: does it go on, on the same diagonal within 3 pixels, or on the next one up or down?
for n, l in T.items():
    big = [q for q in chains(l) if q[2] >= 12]; S = {(k, r): L for k, r, L in chains(l) if L >= 5}; cnt = {-1: 0, 0: 0, 1: 0}
    for k, r, L in big:
        e = r + L
        for dk in (-1, 0, 1):
            if any(((k + dk) % 512, (e + g_) % 512) in S for g_ in range(-1, 4)): cnt[dk] += 1
    say(f"{n}: {len(big)} exact runs of 12 or more; at the lower end a run of 5 or more begins on the diagonal before {cnt[-1]}, the same {cnt[0]}, the one after {cnt[1]}")
B = lambda r0, r1, c0, c1: sorted([(L, k, r) for k, r, L in chains(lit) if r0 <= r < r1 and c0 <= (k - r) % 512 < c1 and L >= 10], reverse=True)
for n, b in {"band": (365, 440, 0, 70), "bars, right": (225, 350, 340, 512), "bars, upper middle": (90, 186, 240, 350)}.items(): say(f"{n}: longest exact runs, length (row + column, first row):", " ".join(f"{L}({k},{r})" for L, k, r in B(*b)[:24]))
for n, l in {"level": lit, "upright": lit.T}.items():
    out = []
    for i, a in enumerate(l): d = np.diff(np.r_[0, a.astype(int), 0]); out += [(b - a_, i, a_) for a_, b in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0])]
    out.sort(reverse=True); say(f"{n}: runs of 12 or more: {sum(q[0] >= 12 for q in out)}, longest (length, line, start): {[tuple(int(v) for v in q) for q in out[:8]]}")
