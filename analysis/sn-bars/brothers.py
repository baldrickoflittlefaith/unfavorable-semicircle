"""Is the shape in (+)BROTHER the shape in the other channel's BROTHER?
(+): share of dither (pixels that are not white) in each spot.  Other: amount of edges in each spot (that picture is already edge-filtered; it is 512 x 512 and tiles).
Slide one over the other in 8 directions, 13 sizes (the (+) picture covering 30% to 150% of the tile) and every shift with wrap-round; keep the best likeness |r|, either sign.
Chance: the same search against other pictures of the project, treated the same way, and against the BROTHER tile with the (+) picture's rows in reverse block order."""
import numpy as np, sys, glob
from PIL import Image
G = 64
def dens(a):
    a = a.astype(float); g = np.abs(np.diff(a, axis=0, append=a[-1:])) + np.abs(np.diff(a, axis=1, append=a[:, -1:])); g = np.sqrt(g.sum(2) if g.ndim == 3 else g)
    im = Image.fromarray(g.astype(np.float32)).resize((G, G), Image.BOX); return np.asarray(im)
def search(D, M):
    F = np.fft.rfft2(D); F2 = np.fft.rfft2(D * D); best = (0,)
    for t in range(8):
        m0 = np.rot90(M, t % 4); m0 = m0.T if t >= 4 else m0
        for z in np.linspace(.3, 1.5, 13):
            k = int(round(z * G)); m = np.asarray(Image.fromarray(m0.astype(np.float32)).resize((k, k), Image.BOX if k <= 100 else Image.BILINEAR)).astype(float)
            m = m - m.mean(); c = np.zeros((G, G)); o = np.zeros((G, G))
            for y in range(0, k, G):
                for x in range(0, k, G): p = m[y:y + G, x:x + G]; c[:p.shape[0], :p.shape[1]] += p; o[:p.shape[0], :p.shape[1]] += 1
            cor = lambda f, w: np.fft.irfft2(f * np.conj(np.fft.rfft2(w)), s=(G, G))
            n = k * k; num = cor(F, c); mean = cor(F, o) / n; var = cor(F2, o) / n - mean ** 2; r = num / n / np.sqrt(np.maximum(var, 1e-9)) / m.std()
            i = np.abs(r).argmax()
            if abs(r.flat[i]) > abs(best[0]): best = (float(r.flat[i]), "turn %d%s" % (t % 4 * 90, " mirrored" if t >= 4 else ""), "size %.1f" % z, tuple(int(v) * 8 for v in divmod(i, G)))
    return best
P = np.asarray(Image.open("analysis/sn-bars/pictures/brother-colour-filled.png")).astype(int); M = (P.sum(2) < 760).astype(float); M = np.asarray(Image.fromarray(M.astype(np.float32)).resize((50, 50), Image.BOX))
B = np.fromfile("analysis/sources-study/kept/brother.rgb", np.uint8); B = B[:512 * 512 * 3].reshape(512, 512, 3)
bd = np.asarray(Image.fromarray(np.sqrt(B.astype(float).sum(2)).astype(np.float32)).resize((G, G), Image.BOX))
print("other BROTHER, brightness:", search(bd, M)); print("other BROTHER, edges:", search(dens(B), M))
rows = []
for f in sorted(glob.glob("analysis/pictures-study/gallery/*.png")):
    if "brother" in f: continue
    a = np.asarray(Image.open(f).convert("RGB").resize((512, 512), Image.BOX)); rows.append((abs(search(dens(a), M)[0]), f.split("/")[-1]))
rows.sort(reverse=True); print(len(rows), "other pictures, edges, |r|:", [(round(r, 2), f) for r, f in rows])
c = []
for s in range(1, 25): R = np.random.default_rng(s); q = np.roll(np.rot90(M[::-1], R.integers(4)), tuple(R.integers(5, 45, 2)), (0, 1)); c.append(abs(search(bd, q)[0]))
print("BROTHER brightness against (+) with its edges wrapped round at 24 random places:", np.round(sorted(c)[::-1], 2))
