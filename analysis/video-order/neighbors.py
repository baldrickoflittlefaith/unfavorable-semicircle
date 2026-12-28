"""F1 to F4 of CHECKS.txt: are neighboring sounds of the ten seasons that use every character related, in three orders?
From the project folder:  PYTHON -B analysis/video-order/neighbors.py FOLDER > analysis/video-order/neighbors.txt      (FOLDER from copies.py)"""
import csv
import sys

import numpy as np

SIGNS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
SEASONS = "2 3 4 5 7b 8 11 13 14 16".split()
rng = np.random.default_rng(20151225)
with open("sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv", encoding="utf-8") as file:
    listed = {r["youtube_id"]: r["upload_time_as_listed"] for r in csv.DictReader(file, delimiter="\t")}


def code(sound):
    return SIGNS.index(sound) if len(sound) == 1 else 36 if sound.startswith("ABC") else -1


def series(name, by_list=False):
    """The sounds of each season as numbers: 0 to 35 a character, 36 the whole reading, -1 unread."""
    seasons = {}
    for r in csv.DictReader(open(f"{sys.argv[1]}/{name}/analysis/videos.csv", encoding="utf-8")):
        if r["series"] == "unnamed":
            seasons.setdefault(r["season"], []).append((listed[r["youtube_id"]], code(r["char"])))
    seasons["7b"] = seasons.pop("7")[270:]                       # 7a says only 0 and 1
    return {s: np.array([c for _, c in (sorted(seasons[s], key=lambda x: x[0]) if by_list else seasons[s])]) for s in SEASONS}


def grid(parts, distance=1):
    g = np.zeros(37 * 37)
    for x in parts:
        a, b = x[:-distance], x[distance:]
        ok = (a >= 0) & (b >= 0)
        g += np.bincount(a[ok] * 37 + b[ok], minlength=37 * 37)
    return g.reshape(37, 37)


def uneven(g):
    e = g.sum(1, keepdims=True) * g.sum(0) / g.sum()
    return ((g - e) ** 2 / np.maximum(e, 1e-9)).sum()


def measures(g):
    """Full grid, 36 characters, 26 letters, antisymmetric part and symmetric part of the 36, whole reading twice, any sound twice."""
    c = g[:36, :36]
    e = np.maximum(c.sum(1, keepdims=True) * c.sum(0) / c.sum(), 1e-9)
    d = (c - e) / np.sqrt(e)
    return np.array([uneven(g), uneven(c), uneven(g[:26, :26]), (((d - d.T) / 2) ** 2).sum(), (((d + d.T) / 2) ** 2).sum(), g[36, 36], np.trace(g)])


NAMES = ("full grid", "36 characters", "26 letters", "antisymmetric", "symmetric", "reading twice", "any sound twice")
orders = {"OLD": series("OLD"), "NEW": series("NEW"), "listed": series("NEW", True)}


def compare(parts, copies):
    real = measures(grid(parts))
    chance = np.array([measures(grid([rng.permutation(x) for x in parts])) for _ in range(copies)])
    return real, chance.mean(0), chance.std(0), ((chance >= real).sum(0) + 1) / (copies + 1)


print("F1. Ten seasons. Measured, average of 10,000 shuffles, and P (share of shuffles as high)")
for name, seasons in orders.items():
    real, mean, sd, p = compare(list(seasons.values()), 10000)
    print(f"  {name:6} " + "; ".join(f"{n} {r:.0f} ({m:.0f}), P {q:.4f}" for n, r, m, q in zip(NAMES, real, mean, p)), flush=True)
print("F2. The same by season, 2,000 shuffles")
for name in ("OLD", "NEW"):
    for s, parts in [(s, [x]) for s, x in orders[name].items() if len(x) > 500] + [("all but 16", [x for s, x in orders[name].items() if s != "16"])]:
        real, mean, sd, p = compare(parts, 2000)
        print(f"  {name} {s:>10} " + "; ".join(f"{n} {r:.0f} ({m:.0f}), P {q:.3f}" for n, r, m, q in zip(NAMES, real, mean, p)), flush=True)
print("F3. Long sounds against short ones: of the pairs of one long and one short character, how often the long one comes second")
lengths = dict(line.split("\t")[:2] for line in open("analysis/mnat-repo/first/voice_lengths.tsv") if line[0] in SIGNS and line[1] == "\t")
size = np.array([float(lengths[c]) for c in SIGNS])
long = size > np.median(size)
for name, seasons in orders.items():
    g = grid(list(seasons.values()))[:36, :36]
    after, before = g[~long][:, long].sum(), g[long][:, ~long].sum()
    print(f"  {name}: {after:.0f} of {after + before:.0f}, {(after - before) / np.sqrt(after + before):+.1f} standard deviations from half")
g = grid(list(orders["NEW"].values()))
e = g.sum(1, keepdims=True) * g.sum(0) / g.sum()
z = (g - e) / np.sqrt(e)
top = np.argsort(-abs(z).ravel())[:12]
print("  NEW, the cells furthest from chance:", ", ".join(f"{(SIGNS + '*')[i // 37]}{(SIGNS + '*')[i % 37]} {g.flat[i]:.0f} for {e.flat[i]:.0f}" for i in top))
print("F4. Unevenness of the 36 characters at distances 1 to 200")
for name, seasons in orders.items():
    v = np.array([uneven(grid(list(seasons.values()), k)[:36, :36]) for k in range(1, 201)])
    print(f"  {name}: distance 1 {v[0]:.0f}, rank {int((v > v[0]).sum()) + 1} of 200; the highest {v.max():.0f} at {int(v.argmax()) + 1}; average {v.mean():.0f}, spread {v.std():.0f}")
