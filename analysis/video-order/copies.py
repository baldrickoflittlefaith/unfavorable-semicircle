"""Makes two copies of the project folder, OLD and NEW, that differ only in the order of the original series: OLD has that of videos.csv, NEW the better one.
Older programs then run in both without a change. Everything else is a link, except the folders that those programs write to, which are copied.
From the project folder:  ST_TMP=EMPTY PYTHON -B analysis/video-order/copies.py FOLDER      (FOLDER outside the project)"""
import collections
import csv
import gzip
import os
import shutil
import sys

import numpy as np

sys.path.insert(0, "analysis/straighten")
import st

HOME, OUT = os.getcwd(), os.path.abspath(sys.argv[1])
WRITTEN = ("original-series", "letters-page", "original-series-page", "skill-share", "mnat-round2", "mnat-round13")
FIRST = "analysis/hunt/kept/videos-first-version.csv.gz"            # the older list, in the order of tab.npz

# the better order: the earlier of the file's time and the listed time less 6 s (4 s in seasons 15 to 17)
place, clock = {}, {}
for s in range(1, 26):
    _, times, titles = st.season(s)
    for i, ((file, listed), (_, address)) in enumerate(zip(times, titles)):
        place[address], clock[address] = (s, i), int(min(file, listed - st.back(s)))


def read(file):
    rows = list(csv.DictReader(file))
    return rows, list(rows[0])


def write(name, rows, columns):
    with open(name, "w", encoding="utf-8", newline="") as file:
        out = csv.DictWriter(file, columns)
        out.writeheader()
        out.writerows(rows)


def better(rows):
    """Row numbers in the better order. The seasons stay where the list has them; BRILL is not touched."""
    seasons = collections.defaultdict(list)
    for i, r in enumerate(rows):
        if r["series"] == "unnamed":
            seasons[r["season"]].append(i)
    order = [i for s in seasons for i in sorted(seasons[s], key=lambda i: place[rows[i]["youtube_id"]])]
    return order + [i for i, r in enumerate(rows) if r["series"] != "unnamed"]


def reordered(rows):
    out = [dict(rows[i]) for i in better(rows)]
    for n, r in enumerate(out):
        if r["series"] == "unnamed":
            r["order"], r["time_utc_epoch"] = n, clock[r["youtube_id"]]
    return out


def link(source, target, skip=()):
    os.makedirs(target)
    for name in os.listdir(source):
        if name not in skip:
            os.symlink(os.path.join(source, name), os.path.join(target, name))


with open("analysis/videos.csv", encoding="utf-8", newline="") as file:
    videos, columns = read(file)
with gzip.open(FIRST, "rt", encoding="utf-8", newline="") as file:
    first, columns1 = read(file)
table = dict(np.load("analysis/layout/tab.npz", allow_pickle=True))
for name in ("OLD", "NEW"):
    new, top = name == "NEW", os.path.join(OUT, name)
    link(HOME, top, ("analysis", ".git"))
    link(HOME + "/analysis", top + "/analysis", ("videos.csv", "layout", *WRITTEN))
    for folder in WRITTEN:
        shutil.copytree("analysis/" + folder, f"{top}/analysis/{folder}")
    write(top + "/analysis/videos.csv", reordered(videos) if new else videos, columns)
    write(top + "/first.csv", reordered(first) if new else first, columns1)
    os.makedirs(top + "/analysis/layout")
    changed = {k: v[better(first)] for k, v in table.items()} if new else dict(table)
    if new:
        changed["t"] = np.array([int(r["time_utc_epoch"] or 0) for r in reordered(first)])
    np.savez(top + "/analysis/layout/tab.npz", **changed)

# how much changes: the share of videos whose next video is another one
old, new = ([r for r in csv.DictReader(open(f"{OUT}/{n}/analysis/videos.csv", encoding="utf-8")) if r["series"] == "unnamed"] for n in ("OLD", "NEW"))
assert sorted(r["youtube_id"] for r in old) == sorted(r["youtube_id"] for r in new)
print("season videos  share with another next video  share at another place  largest move")
for s in map(str, range(1, 26)):
    a, b = ([r["youtube_id"] for r in q if r["season"] == s] for q in (old, new))
    after, at = dict(zip(b, b[1:])), {x: i for i, x in enumerate(b)}
    print(f"{s:>6} {len(a):6} {np.mean([after.get(x) != y for x, y in zip(a, a[1:])]):10.1%} {np.mean([x != y for x, y in zip(a, b)]):10.1%} {max(abs(at[x] - i) for i, x in enumerate(a)):6}")
