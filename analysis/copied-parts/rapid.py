"""RAPID: the two places of the best move side by side   -> rapid-places.png (rows 325 to 445, columns 230 to 370; the same moved by -128, +125)"""
import numpy as np
from PIL import Image
a = np.fromfile("viewer/composites/one-offs/rapid.rgb", np.uint8).reshape(-1, 3)[1:].reshape(500, 500, 3); p = a[325:445, 230:370]; q = a[197:317, 355:495]
g = lambda x: np.kron(x, np.ones((5, 5, 1), np.uint8)); s = np.stack([p.max(2), q.max(2), q.max(2)], -1); d = np.full((600, 15, 3), 128, np.uint8); Image.fromarray(np.concatenate([g(p), d, g(q), d, g(s)], 1)).save("analysis/copied-parts/rapid-places.png")
L = a.max(2) > 30; P = L[325:445, 230:370]; r = []                    # share of the lit pixels of the first place that are lit at the second, at moves along the slant
for d in range(-14, 15): r.append((round(max((P & L[325 - 128 + d + e:445 - 128 + d + e, 230 + 125 - d:370 + 125 - d][:120, :140]).sum() / P.sum() if 370 + 125 - d <= 500 else 0 for e in (-1, 0, 1)), 3), d))
open("analysis/copied-parts/rapid.txt", "w").write("lit pixels of the first place that are lit at the second too, by the step along the slant (share, step), highest first: " + str(sorted(r, reverse=True)[:12]) + f"\nlit in the second place altogether: {L[197:317, 355:495].mean():.3f}; a copy would give about 1 at one step and far less at the others\n")
