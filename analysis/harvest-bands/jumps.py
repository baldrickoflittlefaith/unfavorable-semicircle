"""Do the colours jump at one of the six places only? See CHECKS.txt. PYTHON -B analysis/harvest-bands/jumps.py"""
import numpy as np
raw = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(700, 750, 3); p = raw[:, [c for c in range(750) if c % 15 != 8]].astype(float)[629:699, :, :2]; rng = np.random.default_rng(1)
J = [(r, c) for r in range(70) for c in range(4, 697) if np.abs(p[r, c] - p[r, c - 1]).max() >= 3 and np.abs(p[r, c:c + 4].mean(0) - p[r, c - 4:c].mean(0)).max() >= 3]; J = np.array(J)
for name, k in (("rows 630-674", J[:, 0] < 45), ("rows 676-699", J[:, 0] > 45), ("both", J[:, 0] >= 0)):
    j = J[k]
    for m, w in (("column + row", 1), ("column", 0), ("column + 2 row", 2), ("column + 3 row", 3), ("column + 4 row", 4), ("column + 5 row", 5)):
        n = np.bincount((j[:, 1] + w * j[:, 0]) % 6, minlength=6); t = max(np.bincount((j[:, 1] + rng.integers(0, 6, 70)[j[:, 0]]) % 6, minlength=6).max() for _ in range(2000))
        print("%s, (%s) mod 6: %d jumps, by place %s, fullest %.2f, highest of 2000 trials %.2f" % (name, m, len(j), n.tolist(), n.max() / len(j), t / len(j)))
