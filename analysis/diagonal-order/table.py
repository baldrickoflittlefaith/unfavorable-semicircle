"""Check 3: which corner comes again how many triangles later.   table.py > table.txt"""
import sys, numpy as np; from data import *
def table(T, t, ks):
    s = np.stack([L(T[:, i] - T[:, (i + 1) % 3]) for i in range(3)], 1).min(1) > t; o = np.zeros((len(ks), 3, 3))
    for a, k in enumerate(ks): g = s[k:] & s[:-k]; d = L(T[:-k][g][:, :, None] - T[k:][g][:, None]); o[a] = (d <= t).mean(0)
    return o, s.mean()
def full(T, t): a, w = table(T, t, range(1, 61)); b, _ = table(T, t, range(61, 121)); return a, b.mean(0), w
if __name__ == "__main__":
    np.set_printoptions(precision=3, suppress=True, linewidth=220); M = ["v-rings", "v-ico", "v-remesh", "v-decimate", "v-mirror", "v-screw", "v-metaball", "v-cubes"]; r = np.random.default_rng(6)
    for group, t in ((["diagonal"], 1.), (["slim-0", "slim-1", "slim-2", "slim-3"], 2.)):
        F = {n: full(load(n), t) for n in group + (M if t == 1. else [])}
        for n, (a, b, w) in F.items(): print(f"{n}: equal within {t}; three corners apart in {w:.2f}; k 61-120 mean {b.mean():.4f}"); [print(f"   k {k}: A {a[k-1][0]} B {a[k-1][1]} C {a[k-1][2]}") for k in (1, 2, 3, 4)]; q = a.sum((1, 2)); print("   any corner again, k 1 to 60:", q.round(2).tolist())
        if t == 1.:
            print("distance between tables (root mean square, x 1000)"); names = list(F); D = lambda x, y: 1000 * np.sqrt(((x - y) ** 2).mean()); print("   DIAGONAL to", {n: round(D(F["diagonal"][0], F[n][0]), 1) for n in names[1:]}, "to itself with runs of 16 shuffled", round(D(F["diagonal"][0], full(runs(load("diagonal"), 16, r), t)[0]), 1))
            h = load("diagonal"); print("   DIAGONAL's two halves to each other", round(D(full(h[:7350], t)[0], full(h[7350:], t)[0]), 1)); print("   made to made", {(x, y): round(D(F[x][0], F[y][0]), 1) for i, x in enumerate(names[1:]) for y in names[i + 2:]})
