"""Does CRIMP's added-up picture fit the middle of DELOCK? See CHECKS.txt. Run: python3 -I analysis/families/lock-links/crimp.py"""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
D = frames(find("*DELOCK*")).mean(0); C = frames(find("*CRIMP*")); pics = {"brightest": C.max(0).astype(float), "average": C.mean(0)}


def ncc(big, t):
    """Likeness of t to big at every place where it lies fully inside."""
    h, w = t.shape; H, W = big.shape; s = (H + h, W + w); f = lambda a: np.fft.rfft2(a, s); t = t - t.mean()
    c = lambda a, b: np.fft.irfft2(f(a) * np.conj(f(b)), s)[:H - h + 1, :W - w + 1]
    one = np.ones_like(t); v = c(big ** 2, one) - c(big, one) ** 2 / t.size
    return c(big, t) / np.sqrt(np.maximum(v, 1e-6) * (t ** 2).sum() + 1e-9)


def resize(a, n): return np.asarray(Image.fromarray(a.astype(np.float32)).resize((n, n), Image.BILINEAR if n >= 50 else Image.BOX), float)
S = [round(.5 + .025 * i, 3) for i in range(61)]


def best(a):
    r = (-9,)
    for s in S:
        m = ncc(D, resize(a, round(50 * s))); i = np.unravel_index(m.argmax(), m.shape); r = max(r, (float(m[i]), s, int(i[0]), int(i[1])))
    return r


# Lukidot's own place and size, from the picture alone
L = np.asarray(Image.open(P + "/sources/community-wiki/docs/crimp_delock.webp").convert("L"), float); z = 100 / L.shape[0]; r = (-9,)
for n in range(150, 320): m = ncc(L, np.asarray(Image.fromarray(pics["brightest"].astype(np.float32)).resize((n, n), Image.NEAREST), float)); i = np.unravel_index(m.argmax(), m.shape); r = max(r, (float(m[i]), n, int(i[0]), int(i[1])))
ls, ly, lx = r[1] * z / 50, r[2] * z, r[3] * z
print(f"Lukidot's overlay: CRIMP found in it with likeness {r[0]:.2f}, size {ls:.3f}, top left at row {ly:.1f}, column {lx:.1f} of DELOCK")
O = other_pictures()
for k, a in pics.items():
    n = round(50 * ls); m = ncc(D, resize(a, n)); y, x = round(ly), round(lx); far = np.ones(m.shape, bool); far[max(0, y - 2):y + 3, max(0, x - 2):x + 3] = False
    print(f"\nCRIMP, {k}\n A. at Lukidot's place: {m[y, x]:.3f}; within 1 pixel {m[y-1:y+2, x-1:x+2].max():.3f}; share of other places below it {100 * (m[far] < m[y, x]).mean():.1f}%; highest elsewhere {m[far].max():.3f}")
    b = best(a); print(" B. best of the search: %.3f at size %.3f, row %d, column %d" % b)
    w = {q: best(f(a)) for q, f in ways.items()}; print(" C. turned and mirrored:", "; ".join(f"{q} {v[0]:.3f}" for q, v in w.items()))
    if k == "brightest": c = sorted(((*best(p), q) for q, p in O.items()), reverse=True); 
    print(f"    {len(c)} other pictures; {sum(v[0] >= b[0] for v in c)} score as high; the top ones:", "; ".join(f"{v[-1]} {v[0]:.3f}" for v in c[:12]))
    print("    RECOVER:", "; ".join(f"{v[-1]} {v[0]:.3f}" for v in c if "RECOVER" in v[-1]))
