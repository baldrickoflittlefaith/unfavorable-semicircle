"""coordinator_check.py : written apart, reads viewer/composites/one-offs/harvest.rgb itself. Dark bands of HARVEST, rows 630 to 699.
If blue is a height over the position (red, green), two pixels of different rows at nearly one position (within 1 in each) must agree in blue.
Printed: variance of the blue difference of such pairs against pairs of pixels taken at random from different rows (1 = no agreement, 0 = full), the same for red over (green, blue) and green over (red, blue); and how much of the blue differs between rows at all."""
import numpy as np
raw = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(700, 750, 3); p = raw[:, [c for c in range(750) if c % 15 != 8]].astype(int)[629:699]
P = p.reshape(-1, 3); row = np.repeat(np.arange(70), 700); rng = np.random.default_rng(0)
for h, a, b in ((2, 0, 1), (0, 1, 2), (1, 0, 2)):
    cell = {}; D = []
    for i, (u, v) in enumerate(P[:, [a, b]]): cell.setdefault((u//2, v//2), []).append(i)
    for l in cell.values():
        l = np.array(l); q = rng.permutation(l); l = l[:400]; q = q[:400]; ok = row[l] != row[q]; D += list(P[l[ok], h]-P[q[ok], h])
    D = np.array(D); i, j = rng.integers(0, len(P), (2, 200000)); k = row[i] != row[j]; R = (P[i, h]-P[j, h])[k]
    print("%s as height: %d pairs at one position, difference squared %.2f; random pairs %.2f; ratio %.2f" % ("RGB"[h], len(D), (D**2).mean(), (R**2).mean(), (D**2).mean()/(R**2).mean()))
m = np.array([P[row == r].mean(0) for r in range(70)]); s = np.array([P[row == r].std(0) for r in range(70)]); print("each row: middle spread of red, green, blue inside a row %s; between the rows' means %s" % (np.median(s, 0).round(1), m.std(0).round(1)))
