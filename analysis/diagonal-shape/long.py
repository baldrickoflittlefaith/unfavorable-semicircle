"""Check 2c: the shortest usable edge is set on CULLET, then used on DIAGONAL."""
import numpy as np; from common import *; from near import near
rng = np.random.default_rng(1); LEAST = (4, 6, 8, 10, 12, 16, 20)
q = np.fromfile("viewer/composites/one-offs/cullet.rgb", np.uint8).reshape(-1, 3).astype(float); q = yuv(q[:len(q) // 6 * 6].reshape(-1, 6, 3)[:, :3]); h = turned(q, rng); pick = None
def line(T, l): m, o, s, t = near(T, 1., l); a, b = t.sum(0); return a / max(b, 1), a, b, f"shortest {l:2d}: {m:6d} edges | opposite {o:.3f}, same-way {s:.3f} | pairs {a} : {b} = {a / max(b, 1):.2f}", t
for l in LEAST:
    r, *_, x, _ = line(q, l); r2, *_, y, _ = line(h, l); print("CULLET           ", x); print("  half turned    ", y, flush=True)
    if pick is None and r >= 3 and r2 < 1.3: pick = l
print("SET ON CULLET: shortest edge", pick)
c = np.load(f"{W}/colours.npy"); T = c.reshape(-1, 3, 3)
sets = (("DIAGONAL         ", T), ("NO 1 from frame 1", c[1:-2].reshape(-1, 3, 3)), ("NO 2 from frame 2", c[2:-1].reshape(-1, 3, 3)), ("NO 3 swapped     ", swapped(T, rng)), ("NO 4 half turned ", turned(T, rng)))
for l in LEAST:
    print("--- shortest", l, "<- the one that counts" if l == pick else "")
    for nm, X in sets:
        *_, x, t = line(X, l); print(nm, x, flush=True)
        if nm.startswith("DIAGONAL"): print("     by k, opposite", t[:, 0].tolist(), "same-way", t[:, 1].tolist())
