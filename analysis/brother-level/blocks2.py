"""Step 2b, later addition 1: repeated pieces, judged by neighbouring blocks that name the same move.   -> blocks2.txt"""
from common import *
from scipy.ndimage import gaussian_filter
log = open(OUT + "blocks2.txt", "w")
def say(*a): print(*a); print(*a, file=log, flush=True)
B, ST = 48, 24; S = gaussian_filter((g > 30).astype(np.float32), 1, mode="wrap")
one = np.zeros((512, 512)); one[:B, :B] = 1; fo = np.conj(np.fft.rfft2(one)); fs = np.fft.rfft2(S)
m = np.fft.irfft2(fs * fo, (512, 512)); sd = np.sqrt(np.maximum(np.fft.irfft2(np.fft.rfft2(S * S) * fo, (512, 512)) - m * m / B**2, (B * .02)**2))
P = list(range(0, 504, ST)); best, plain = {}, {}; dd = np.minimum(np.arange(512), 512 - np.arange(512)); near = np.maximum(dd[:, None], dd[None]) < 12; h = abs(np.arange(512) - 256) <= 3; near2 = near | (h[:, None] & h[None])
for r in P:
    for c in P:
        b = np.roll(S, (-r, -c), (0, 1))[:B, :B]
        if (b > .3).mean() < .03: continue
        for i in range(8):
            t = np.rot90(b[:, ::-1] if i > 3 else b, i % 4); t = t - t.mean(); e = np.zeros((512, 512)); e[:B, :B] = t
            z = np.fft.irfft2(fs * np.conj(np.fft.rfft2(e)), (512, 512)) / sd / np.linalg.norm(t)
            if i == 0:
                y = np.where(np.roll(near, (r, c), (0, 1)), -1, z); p = np.unravel_index(y.argmax(), y.shape); plain[r, c] = ((p[0] - r) % 512, (p[1] - c) % 512)
                z = np.where(np.roll(near2, (r, c), (0, 1)), -1, z)
            p = np.unravel_index(z.argmax(), z.shape); best[r, c, i] = (float(z.max()), int(p[0]), int(p[1]))
def turned(i, dr, dc):      # where a step (dr, dc) between blocks goes in position i
    if i > 3: dc = -dc
    for _ in range(i % 4): dr, dc = -dc, dr
    return dr, dc
def agree(a, b, i, dr, dc):
    x, y = best[a + (i,)], best[b + (i,)]; er, ec = turned(i, dr, dc); f = lambda q: abs((q + 256) % 512 - 256); return f(y[1] - x[1] - er) <= 1 and f(y[2] - x[2] - ec) <= 1
keys = sorted({k[:2] for k in best}); rng = np.random.default_rng(3); n = 0; hits = []; chance = 0
for a in keys:
    for dr, dc in ((0, 48), (48, 0)):
        b = (a[0] + dr, a[1] + dc)
        if b not in keys: continue
        for i in range(8):
            n += 1; hits += [(a, b, i)] if agree(a, b, i, dr, dc) else []
            for _ in range(20): chance += agree(a, keys[rng.integers(len(keys))], i, dr, dc) / 20
d = lambda r, c, s: max(abs(r + a - 255.5 - s[0]) + abs(c + b - 255.5 - s[1]) for a in (0, 47) for b in (0, 47))
ins = [k for k in keys if min(d(*k, s) for s in ((0, 0), (256, 256), (-256, 256), (256, -256), (-256, -256))) <= 150]
ok = [abs(plain[k][0] - 256) <= 1 and abs(plain[k][1] - 256) <= 1 for k in ins]
say(f"blocks {len(keys)}; control, inside the known square: {sum(ok)} of {len(ok)} name (256, 256)")
say(f"pairs side by side {n}, agreeing {len(hits)}; by chance with a random partner {chance:.1f}")
for a, b, i in hits:
    third = [k for k in keys for (dr, dc) in ((0, 48), (48, 0), (0, -48), (-48, 0)) for q in (a, b) if k == (q[0] + dr, q[1] + dc) and k not in (a, b) and agree(q, k, i, dr, dc)]
    x = best[a + (i,)]; say(f"  blocks {a} and {b}, {'mirrored, ' if i > 3 else ''}turned {90 * (i % 4)}: first at row {x[1]} column {x[2]} (move {(x[1] - a[0]) % 512}, {(x[2] - a[1]) % 512}), likeness {x[0]:.2f}, {best[b + (i,)][0]:.2f}; third block agrees: {len(third)}")
