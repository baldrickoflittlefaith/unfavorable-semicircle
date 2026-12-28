"""lead5.py : the earlier lead, BROTHER 12 near 93 s in BELT 15 near 193 s, about 5.1 times slower, and the other way round. As waves, 0.25 s at a time."""
from match import *
def go(ka, ta, kb, tb):
    a = load(ka); b = load(kb); s = kb[:2]
    for ca in (0, 1):
        for cb in (0, 1):
            y = b[int(max(0, tb - 40) * SR[s]):int((tb + 40) * SR[s]), cb]; F = Lib(y, SR[s], LIM[s]); F.y = y; best = []
            for t in np.arange(ta - 1, ta + 3, .25):
                for r in one(a[:, ca], SR[ka[:2]], t, .25, 2000, F, LIM[s], 1.015, 9.05, 2): best.append((r[1], r[0], t, tb - 40 + r[3], r[4]))
            best.sort(reverse=True); print(ka, "LR"[ca], "slowed over", kb, "LR"[cb], " | ".join("%.2f at x%.3f, %.2f -> %.2f s, 1%% off %.2f" % (z[0], z[1], z[2], z[3], z[4]) for z in best[:3]), "| best between x4.8 and x5.4: %.2f" % max([z[0] for z in best if 4.8 < z[1] < 5.4], default=0), flush=True)
go("BR12", 93, "BE15", 193); go("BE15", 193, "BR12", 93)
