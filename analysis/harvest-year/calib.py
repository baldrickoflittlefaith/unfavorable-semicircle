"""python calib.py OUT : strength of the damage, set against the undated 2020 mosaic only (CHECKS.txt, PLANTED CASES)."""
from lib_year import *
print(len(names), "clear scenes. By group:", dict(zip(GN, np.bincount(grp, minlength=6).tolist())), "by season:", dict(zip(SN, np.bincount(sea, minlength=3).tolist())), "by satellite:", dict(zip(*[v.tolist() for v in np.unique(sat, return_counts=True)])))
print("group x season:", [[int(((grp == a) & (sea == b)).sum()) for b in range(3)] for a in range(6)])
gate = gate_cases(); dev = [i for i in range(len(names)) if i not in gate]; print("gate cases by group", np.bincount(grp[gate], minlength=6), "development", np.bincount(grp[dev], minlength=6))
black = (pr.pan.max(2) < 30).astype(np.float32); share = float(black[core].mean()); mz = dog(mos, land, 2., 12.); mz = cut(mz)[core]
lk = lambda b: np.corrcoef(seen(b, core, 2., 12.), mz)[0, 1]; T = lk(black); TL = lags(black, core); print("panel: share black %.3f, likeness to the mosaic %.3f, lags 1 2 4 8" % (share, T), np.round(TL, 3))
F = {i: shade(fill(raw[i]), land) for i in dev[::3]}; rows = []
for amp in (.3, .5, .8, 1.2, 1.7, 2.4):
    for ps in (0., .3, .6, .8, .95):
        for sz in (2., 4., 8.):
            if ps == 0 and sz > 2: continue
            g = np.random.default_rng(7); v = [damage(F[i], (amp, ps, sz), share, g) for i in F]; a = np.mean([lk(b) for b in v]); l = np.mean([lags(b, core) for b in v], 0); rows.append((((np.array(l) - TL) ** 2).sum() ** .5 + 5 * max(0, abs(a - T) - .02), amp, ps, sz, a, l))
rows.sort(key=lambda r: r[0])
for r in rows[:6]: print("misfit %.3f noise %.2f patches %.2f size %.0f: likeness %.3f lags" % r[:5], np.round(r[5], 3))
