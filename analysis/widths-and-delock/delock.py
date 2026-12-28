"""Is there a still picture under DELOCK's grid?
Decided before looking: use only pixels that are at least 4 pixels from anything ever brighter than 100, and whose 8 x 8 coding block holds
nothing bright, so that neither blur nor compression can carry white into them. Compare the average of the first half with that of the
second. Chance = the same comparison with the second average slid to every other position (wrapping round). 'Yes' = above all slides
in brightness. Then the same by distance from the lines, for colour, and against melezov's picture.
Usage: python3 -I analysis/widths-and-delock/delock.py > analysis/widths-and-delock/delock.txt"""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
F = P + "/one-offs/first-channel/♐DELOCK-NtbGMcq_dbo.mp4"
b = subprocess.run(["ffmpeg", "-v", "error", "-i", F, "-fps_mode", "passthrough", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
a = np.frombuffer(b, np.uint8).reshape(-1, 15000); N = len(a); Y = a[:, :10000].reshape(-1, 100, 100); big = lambda c: c.reshape(-1, 50, 50).repeat(2, 1).repeat(2, 2)
U, V = big(a[:, 10000:12500]), big(a[:, 12500:]); peak = Y.max(0); bright = peak > 100; yy, xx = np.mgrid[:100, :100]; by, bx = np.where(bright)
dist = np.sqrt(np.stack([((yy - r) ** 2 + (xx - c) ** 2) for r, c in zip(by, bx)]).min(0)); blk = lambda n: np.stack([[bright[r // n * n:r // n * n + n, c // n * n:c // n * n + n].any() for c in range(100)] for r in range(100)])
B8, B16 = blk(8), blk(16); safe = (dist >= 4) & ~B8; safe16 = (dist >= 4) & ~B16
d = np.abs(np.diff(Y.astype(np.int16), axis=0)).mean((1, 2)); print(N, "frames;", int((d > .8).sum()) + 1, "still images one after another;", int(bright.sum()), "pixels ever bright;", int(((dist >= 4)).sum()), "at 4 or more pixels away;", int(safe.sum()), "of them in blocks with no white;", int(safe16.sum()), "in 16 x 16 blocks with no white")
G = (Y - 16.) * 1.164
def halves(Z): return Z[:N // 2].mean(0, dtype=np.float64), Z[N // 2:].mean(0, dtype=np.float64)
def like(p, q, m): return np.corrcoef(p[m], q[m])[0, 1]
def slides(p, q, m):
    out = []
    for r in range(100):
        for c in range(100):
            if (min(r, 100 - r) > 3 or min(c, 100 - c) > 3): k = m & np.roll(m, (r, c), (0, 1)); out.append(like(p, np.roll(q, (r, c), (0, 1)), k) if k.sum() >= min(60, m.sum() // 3) else np.nan)
    o = np.array(out); return o[~np.isnan(o)]
H = {n: halves(Z) for n, Z in (("brightness", Y), ("blue-yellow", U), ("red-green", V))}
for n, (p, q) in H.items():
    s = slides(p, q, safe); print(f"{n}: first half against second, safe pixels: {like(p, q, safe):.3f}; {len(s)} slides: spread {s.std():.3f}, highest {s.max():.3f}; 16 x 16 rule: {like(p, q, safe16) if safe16.sum() > 20 else float('nan'):.3f}; average over the safe pixels {p[safe].mean():.1f}, picture strength (spread of the average) {((p + q) / 2)[safe].std():.2f}")
print("by distance from the nearest bright pixel (brightness, first half against second):", ", ".join(f"{lo}-{lo + 1}: {like(*H['brightness'], (dist >= lo) & (dist < lo + 1.5) & ~bright):.2f} ({int(((dist >= lo) & (dist < lo + 1.5) & ~bright).sum())} px)" for lo in range(1, 9) if ((dist >= lo) & (dist < lo + 1.5)).sum() > 30))
# four quarters, and single moments far apart
Q = [Y[i * N // 4:(i + 1) * N // 4].mean(0) for i in range(4)]; print("four quarters against each other, safe pixels:", [round(float(like(Q[i], Q[j], safe)), 3) for i in range(4) for j in range(i + 1, 4)])
t = Y[::60][:, safe].astype(float); C = np.corrcoef(t); g = np.abs(np.subtract.outer(np.arange(len(t)), np.arange(len(t)))); print("single frames, safe pixels, by seconds apart:", ", ".join(f"{2 * k}: {C[g == k].mean():.2f}" for k in (1, 2, 3, 5, 10, 20, 40, 70)))
M = np.asarray(Image.open(P + "/sources/web-finds/imgur-delock-background/tRGUVfx.png").convert("RGB")).astype(float); rgbm = lambda: None
y, u, v = (Z.mean(0, dtype=np.float64) for Z in (Y, U, V)); yy_, uu, vv = (y - 16) * 1.164, (u - 128) * 1.138, (v - 128) * 1.138; mean = np.stack([yy_ + 1.402 * vv, yy_ - .344 * uu - .714 * vv, yy_ + 1.772 * uu], 2); m = M[:, :, 1]
print("melezov's picture: average red %.1f, green %.1f, blue %.1f in the safe pixels" % tuple(M[safe].mean(0)))
for n, p in (("average brightness", y), ("average green", mean[:, :, 1]), ("average red", mean[:, :, 0]), ("average blue", mean[:, :, 2])):
    s = slides(m, p, safe); print(f"   against our {n}: {like(m, p, safe):.3f}; slides: spread {s.std():.3f}, highest {s.max():.3f}")
one = np.array([like(m, Y[k], safe) for k in range(0, N, 5)]); print("   against single frames: highest %.3f (frame %d), middle %.3f" % (one.max(), one.argmax() * 5, np.median(one)))
np.savez_compressed(DATA + "/delock-average.npz", mean=mean, safe=safe, bright=bright, dist=dist, first=H["brightness"][0], second=H["brightness"][1])
