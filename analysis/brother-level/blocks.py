"""Step 2b: does any other part of the picture stand in it twice, also turned or mirrored?   -> blocks.txt"""
from common import *
from scipy.ndimage import gaussian_filter
log = open(OUT + "blocks.txt", "w")
def say(*a): print(*a); print(*a, file=log, flush=True)
B, ST = 48, 24; soft = lambda p: gaussian_filter((p > 30).astype(np.float32), 1, mode="wrap")
S = soft(g); N = soft(np.concatenate([g[k * 32:(k + 1) * 32] for k in np.random.default_rng(0).permutation(16)], 0))   # null: strips of 32 rows in another order
def prep(T):
    one = np.zeros((512, 512)); one[:B, :B] = 1; fo = np.conj(np.fft.rfft2(one)); m = np.fft.irfft2(np.fft.rfft2(T) * fo, (512, 512)); m2 = np.fft.irfft2(np.fft.rfft2(T * T) * fo, (512, 512))
    return np.fft.rfft2(T), np.sqrt(np.maximum(m2 - m * m / B**2, B * B * 0.02**2))
ts, tn = prep(S), prep(N); turn = [lambda b, k=k, m=m: np.rot90(b[:, ::-1] if m else b, k) for m in (0, 1) for k in range(4)]
rows, null = [], []
for r in range(0, 512, ST):
    for c in range(0, 512, ST):
        b = np.roll(S, (-r, -c), (0, 1))[:B, :B]
        if (b > .3).mean() < .03: continue
        for i, f in enumerate(turn):
            t = f(b); t = t - t.mean(); e = np.zeros((512, 512)); e[:B, :B] = t; fe = np.conj(np.fft.rfft2(e)); n = np.linalg.norm(t)
            z = np.fft.irfft2(ts[0] * fe, (512, 512)) / ts[1] / n; y = np.fft.irfft2(tn[0] * fe, (512, 512)) / tn[1] / n; null.append((y.max(), i))
            known = 0
            if i == 0:
                w = np.roll(z, (-r, -c), (0, 1)); d = np.minimum(np.arange(512), 512 - np.arange(512)); near = np.maximum(d[:, None], d[None]) < 12; k = abs(np.arange(512) - 256) <= 3; k2 = k[:, None] & k[None]
                known = w[k2].max(); w = np.where(near | k2, -1, w); z = np.roll(w, (r, c), (0, 1))
            p = np.unravel_index(z.argmax(), z.shape); rows.append((z.max(), r, c, i, int(p[0]), int(p[1]), known))
null = np.array(null); lim = null[:, 0].max(); say(f"blocks {len(rows) // 8}; null: highest {lim:.3f}, middle {np.median(null[:, 0]):.3f}")
inside = lambda r, c: max(min(abs(r + a - 255.5 - s) + abs(c + b - 255.5 - s2) for s, s2 in ((0, 0), (256, 256), (-256, 256), (256, -256), (-256, -256))) for a in (0, 47) for b in (0, 47)) <= 150
k = [x[6] for x in rows if x[3] == 0 and inside(x[1], x[2])]; say(f"control, blocks wholly inside the known square, either copy: {np.sum(np.array(k) > lim)} of {len(k)} above the null at (256, 256); middle likeness {np.median(k):.3f}")
hits = sorted([x for x in rows if x[0] > lim], reverse=True); say(f"other places above the null: {len(hits)}")
for x in hits[:40]: say(f"  {x[0]:.3f} block row {x[1]} column {x[2]}, {'mirrored, ' if x[3] > 3 else ''}turned {90 * (x[3] % 4)}: at row {x[4]} column {x[5]}, move {(x[4] - x[1]) % 512}, {(x[5] - x[2]) % 512}; at (256, 256) {x[6]:.2f}")
for i in range(8): say(f"  position {i}: highest {max(x[0] for x in rows if x[3] == i):.3f}, null {null[null[:, 1] == i, 0].max():.3f}")
