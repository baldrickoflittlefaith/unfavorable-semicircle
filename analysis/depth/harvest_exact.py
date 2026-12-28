"""Check D, exact: which HARVEST column does each DEPTH column copy, and how far off are the colours? Fills DEPTH's empty cells from HARVEST. python3 -I harvest_exact.py"""
import numpy as np
from PIL import Image
t = np.asarray(Image.open('sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png').convert('RGBA')).astype(int)
w = np.asarray(Image.open('sources/community-wiki/docs/DEPTH_composite.png').convert('RGBA')).astype(int)
h = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8)[:750*700*3].reshape(700, 750, 3).astype(int)
ok = t[..., 3] > 0; D = t[..., :3]
best = []
for x in range(700):
    e = [(np.abs(h[:172, c] - D[:, x]).max(1)[ok[:, x]].mean(), c) for c in range(max(0, x-3), min(750, x+56))]
    e.sort(); best.append((e[0][1], e[0][0], e[1][0]))
b = np.array([q[0] for q in best]); m = ((np.arange(700)+.5)*750/700).astype(int); m2 = np.round(np.arange(700)*749/699).astype(int)
print("best HARVEST column equals floor((x+0.5)*750/700):", (b == m).sum(), "of 700; equals the ends rule:", (b == m2).sum(), "| the two rules differ at", int((m != m2).sum()))
print("HARVEST columns left out:", sorted(set(range(750)) - set(m.tolist())))
e = np.abs(h[:172][:, m] - D).max(2)[ok]
print("pixels", e.size, "| off by 0:", (e == 0).mean().round(4), "| up to 5:", (e <= 5).mean().round(4), "| up to 10:", (e <= 10).mean().round(5), "| worst", e.max())
rng = np.random.default_rng(1); lit = D.max(2) > 40
sl = [(np.abs(h[(np.arange(172)+dy)][:, np.roll(m, dx)] - D).max(2) <= 10)[ok & lit].mean() for dy, dx in zip(rng.integers(5, 500, 200), rng.integers(5, 695, 200))]
print("control, 200 wrong places, lit pixels within 10: highest %.3f; right place: %.4f" % (max(sl), (np.abs(h[:172][:, m] - D).max(2) <= 10)[ok & lit].mean()))
f = D.copy(); f[~ok] = h[:172][:, m][~ok]; end = 30001*4
print("cells filled from HARVEST:", int((~ok).sum()) // 4, "of which never posted (up to 30000):", int((~ok.reshape(-1)[:end]).sum()) // 4)
filled = f.astype(np.uint8); Image.fromarray(filled).save('analysis/depth/DEPTH-172-rows-filled.png', optimize=True)
q = D.copy(); q[~ok] = (0, 90, 255); Image.fromarray(q.astype(np.uint8)).save('analysis/depth/DEPTH-172-rows-gaps-blue.png', optimize=True)
a = t.reshape(-1, 4, 4)[..., 3].min(1) > 0; c = w.reshape(-1, 4, 4)[..., 3].min(1) > 0
print("clips in tomasf.se's copy but not the community wiki's, up to 28512:", [i for i in range(28513) if a[i] and not c[i]], "after:", int(a[28513:].sum()))
