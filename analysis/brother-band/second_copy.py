"""Question 3: does the band stand in the picture a second time?   ... second_copy.py PICTURE"""
from common import *
from scipy.ndimage import gaussian_filter
f = open(OUT + "second_copy.txt", "w")
def say(*a): print(*a); print(*a, file=f)
r, c = np.mgrid[:512, :512]; cw = (c + 256) % 512 - 256; K = r + cw; V = cw - r      # K along the band, V across it (columns left of the cut count as negative)
band = (K >= 363) & (K <= 493) & (V >= -405) & (V <= -355) & (r > 330) & (r < 460); ins = band & (V <= -363); outs = band & (V > -363)
B = gaussian_filter(np.minimum(g, 221), 1, mode="wrap"); X = {}
def moves(mask, P, Q):
    """correlation of P under the mask with Q moved, for all moves (row, column) of the place"""
    m = mask.astype(float); n = m.sum(); p = np.where(mask, P - P[mask].mean(), 0); fp = lambda a: np.fft.fft2(a)
    X = np.fft.ifft2(np.conj(fp(p)) * fp(Q)).real; s = np.fft.ifft2(np.conj(fp(m)) * fp(Q)).real; s2 = np.fft.ifft2(np.conj(fp(m)) * fp(Q * Q)).real
    return X / np.sqrt((p ** 2).sum() * np.maximum(s2 - s * s / n, 1e-3 * n))
rng = np.random.default_rng(5)
def judge(n, mask):
    C = moves(mask, B, B); far = np.hypot((np.arange(512) + 256) % 512 - 256, 0); d = np.hypot(far[:, None], far[None]); C[d < 12] = -9; o = np.argsort(-C.ravel())[:4]; at = C[256, 256]; rp = C[tuple(rng.integers(0, 512, (2, 1300)))]; rp = rp[rp > -5][:1000]
    near = C[253:260, 253:260]; say(f"{n}: {mask.sum()} pixels, {lit[mask].sum()} lit. At the move by 256 and 256: {at:.3f}, rank {int((C > at).sum()) + 1} of {(C > -5).sum()}; best within 3 pixels of it {near.max():.3f} at {tuple(int(x) + 253 for x in np.unravel_index(near.argmax(), near.shape))}; 1,000 random places: highest {rp.max():.3f}, median {np.median(rp):.3f}, over it {(rp >= at).sum()}. Best moves:", ", ".join(f"({i // 512},{i % 512}) {C.ravel()[i]:.3f}" for i in o))
    return C
judge("whole band", band); judge("band, inside the corner square", ins); judge("band, outside it", outs)
say("likeness by distance across the band, strips of 5 units of column - row (0.71 pixel each):")
for v in range(-410, -335, 5):
    m = (K >= 363) & (K <= 493) & (V >= v) & (V < v + 5) & (r > 320) & (r < 470); a, b = B[m], np.roll(B, (-256, -256), (0, 1))[m]; l, l2 = lit[m], np.roll(lit, (-256, -256), (0, 1))[m]
    say(f"  {v} to {v + 4}: {np.corrcoef(a, b)[0, 1]:+.3f}, lit {l.sum()} and {l2.sum()}, both {(l & l2).sum()}, by chance {l.mean() * l2.sum():.0f}")
m = ins & lit; l2 = np.roll(g, (-256, -256), (0, 1)); say(f"inside: of {m.sum()} lit pixels {(l2[m] > 30).sum()} are lit in the other copy, {(abs(l2[m] - g[m]) <= 8).sum()} at the same level")
# quarter turns and mirrored
T = {"mirrored": lambda a: a[:, ::-1], "mirrored, quarter turn": lambda a: np.rot90(a[:, ::-1]), "mirrored, half turn": lambda a: np.rot90(a[:, ::-1], 2), "mirrored, three quarters": lambda a: np.rot90(a[:, ::-1], 3), "quarter turn": lambda a: np.rot90(a), "half turn": lambda a: np.rot90(a, 2), "three quarters": lambda a: np.rot90(a, 3)}
def bestof(mask): return max(moves(mask, B, h(B)).max() for h in T.values())
for n, h in T.items(): C = moves(band, B, h(B)); say(f"  whole band against the picture {n}: best {C.max():.3f}")
nb = lit[band].sum(); z = []
while len(z) < 200:
    s = tuple(rng.integers(0, 512, 2)); m = np.roll(band, s, (0, 1))
    if .5 * nb < lit[m].sum() < 2 * nb: z.append(bestof(m))
b = bestof(band); z = np.array(z); say(f"3b best over all turns {b:.3f}; 200 other boxes of the same shape with half to twice as many lit pixels: highest {z.max():.3f}, median {np.median(z):.3f}, over the band's {(z >= b).sum()}")
