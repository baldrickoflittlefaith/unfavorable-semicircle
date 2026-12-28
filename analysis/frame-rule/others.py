"""5 of CHECKS.txt: the rule, unchanged, on the other videos. nice PYTHON -B analysis/frame-rule/others.py > analysis/frame-rule/others.txt"""
from core import *
sys.path.insert(0, "analysis/shotcut"); from old_ffmpeg import old
def one(name, x, F, W, per, Q=None):
    c = cells(F, 0, 3.2); good = cell_of(OLD, F); i = c.index(good); h = len(x) // 2; k = [place(len(x), F, e) for e in c]
    for t, a, b in (("upper half", 0, h), ("lower half", h, len(x)), ("all", 0, len(x))):
        m = {"V": np.array([V([x[a:b]], [q[a:b]], W) for q in k])}
        if Q is not None: m["D"] = -np.array([D(x[a:b], q[a:b], Q).mean() for q in k])
        for s, v in m.items(): o = np.argsort(-v)[:3]; print(f"{name}, {t}, {s}: best " + ", ".join(f"{float(c[j]):.3f} ({v[j]:.4f})" for j in o) + f" | cell of 2.1: {float(good):.3f} ({v[i]:.4f}), place {int((v > v[i]).sum()) + 1} of {len(c)} | cell of 0.5: {float(cell_of(Fr(1, 2), F)):.3f} ({v[c.index(cell_of(Fr(1, 2), F))]:.4f}) | equal lists every {per} cells", flush=True)
L, B = L22(), B22()
one("LOCK", rd("one-offs/lock"), "38", 250, 15, L); one("RELOCK", rd("one-offs/relock"), "38", 250, 15, L); one("BRILL 49999", rd("one-offs/brill-49999-long"), "38", 1000, 15, B)
x = rd("one-offs/bring"); one("BRING, two rows", x, "60", 294, 1); c = cells("60", 0, 3.2)
print("BRING: lists of the cells begin", {float(e): place(40, "60", e)[:8].tolist() for e in c}, "- every second pixel in all, so only the first frames differ. Counts for 147 x 147:", {float(e): len(fast(21609, "60", e + Fr(1, 4))) for e in c}, "the video has", len(x))
print("BRING, frames 0 to 11:", x[:12].astype(int).tolist())
print("REPEATS (nothing lost): share of the colour changes that fall on a repeat of the rule of ffmpeg 2.8 to 3.4")
for t, l, F, cut in (("BROTHER 0 to 15", [f"series/brother-{i}" for i in range(16)], 23, 0), ("BROTHER 16 to 31, first frame taken off", [f"series/brother-{i}" for i in range(16, 32)], 23, 1), ("DUAL 0 to 9", [f"series/dual-{i}" for i in range(10)], 15, 0)):
    r = []
    for p in l: y = rd(p)[cut:]; d = np.abs(np.diff(y, axis=0)).max(1) > 4; k = old(len(y), F, 30); r.append(d[np.diff(k) == 0].sum() / max(1, d.sum()))
    print(f"   {t}: {np.mean(r):.4f} (highest {max(r):.4f})")
