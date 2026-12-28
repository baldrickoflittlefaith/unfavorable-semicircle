"""Later addition C: LOYAL's four strips of 64 rows   -> loyal.txt, loyal-strips.png"""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
a = np.fromfile("viewer/composites/one-offs/loyal.rgb", np.uint8).reshape(-1, 3)[1:].reshape(256, 256, 3).astype(float); z = a.max(2); z = z - G(z, 4); S = z.reshape(4, 64, 256); rng = np.random.default_rng(1); out = open("analysis/copied-parts/loyal.txt", "w")
def say(*q): print(*q); print(*q, file=out)
c = lambda p, q: float(np.corrcoef(p.ravel(), q.ravel())[0, 1])
for n, h in (("left", slice(0, 128)), ("right", slice(128, 256))):
    T = S[:, :, h]
    for i in range(4):
        for j in range(i + 1, 4): o = [c(T[i], np.roll(T[j], tuple(rng.integers((3, 3), (61, 125))), (0, 1))) for _ in range(200)]; say(f"{n} half, strips {i + 1} and {j + 1}: likeness {c(T[i], T[j]):.3f}, at 200 other moves at most {max(o):.3f}")
    say(f"{n} half: mean of strips 1 and 2 against mean of strips 3 and 4: {c(T[0] + T[1], T[2] + T[3]):.3f}")
say(f"left against right half of the mean strip: {c(S.mean(0)[:, :128], S.mean(0)[:, 128:]):.3f}")
m = a.reshape(4, 64, 256, 3).mean(0); g = lambda u: np.kron(np.clip(u, 0, 255).astype(np.uint8), np.ones((5, 5, 1), np.uint8)); d = np.full((15, 1280, 3), 128, np.uint8)
Image.fromarray(np.concatenate([g(a[:64]), d, g(a[128:192]), d, g((m - m.mean()) * 1.6 + 110)])).save("analysis/copied-parts/loyal-strips.png")
