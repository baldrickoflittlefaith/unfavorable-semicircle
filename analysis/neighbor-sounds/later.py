"""L2 and L3 of CHECKS.txt.   python -B analysis/neighbor-sounds/later.py > analysis/neighbor-sounds/later.txt"""
from scipy.stats import rankdata

from common import *

rng = np.random.default_rng(4)
data = ordered(load(sizes=True))
D = [data[s] for s in SEASONS]
parts = [d["x"] for d in D]
cut = lambda v, n: np.floor((rankdata(v, "average") - .5) / len(v) * n).astype(int)
print("L2. Shuffled among videos with like gaps before and after")
for name, clock, extra in (("6 x 6 classes, better order", "when", 1), ("6 x 6 classes and 3 of lateness", "when", 3)):
    groups = []
    for d in D:
        g = np.diff(d[clock]); before, after = np.r_[np.median(g), g], np.r_[g, np.median(g)]
        k = cut(before, 6) * 100 + cut(after, 6) * 10 + (cut(d["file"] - d["listed"], extra) if extra > 1 else 0)
        groups.append([np.flatnonzero(k == v) for v in np.unique(k)])
    def make():
        out = []
        for x, gs in zip(parts, groups):
            y = x.copy()
            for i in gs: y[i] = x[rng.permutation(i)]
            out.append(y)
        return out
    c = np.array([U(make()) for _ in range(5000)])
    print(f"  {name:34} U {U(parts):.0f}, copies {c.mean():.0f} spread {c.std():.0f}, P {pval(U(parts), c):.4f}; {sum(map(len, groups))} classes")
g = np.concatenate([np.diff(d["when"]) for d in D]); nx = np.concatenate([d["x"][1:] for d in D])
m = np.array([np.median(g[nx == k]) for k in range(37)]); mean = np.array([np.mean(np.minimum(g[nx == k], 60)) for k in range(37)])
print("  gap before a video, mean in seconds (gaps above 60 as 60), by its sound:", " ".join(f"{SIGNS[k]} {mean[k]:.1f}" for k in np.argsort(mean)))
print(f"  correlation of this mean with the length of the sound, 36 characters: {np.corrcoef(mean[:36], LENGTH[:36])[0, 1]:.2f}")
print("L3. Size of the file against the size of the next")
own, rest = [], []
for d in D:
    r = (rankdata(d["size"]) - (len(d["x"]) + 1) / 2) / len(d["x"]); x = d["x"] % 38
    a = np.bincount(x, r, 38) / np.maximum(np.bincount(x, minlength=38), 1); own.append(a[x] - a[x].mean()); rest.append(r - a[x])
f = lambda q: sum((v[1:] * v[:-1]).sum() for v in q) / sum((v ** 2).sum() for v in q)
for n, q in (("part given by the sound", own), ("the rest", rest)):
    c = np.array([f([rng.permutation(v) for v in q]) for _ in range(2000)])
    print(f"  {n:24} {f(q):+.4f}, spread by chance {c.std():.4f}, P {pval(f(q), c, True):.4f}")
