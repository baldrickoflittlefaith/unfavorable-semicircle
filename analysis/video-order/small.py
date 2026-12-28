"""T1, T12, T14, T15, T18 (words) and T19 of CHECKS.txt: the small tests, in the old and the better order.
From the project folder:  PYTHON -B analysis/video-order/small.py FOLDER > analysis/video-order/small.txt      (FOLDER from copies.py and work-folder.sh)"""
import csv
import sys

import numpy as np

F = sys.argv[1]
rng = np.random.default_rng(7)
with open("sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv", encoding="utf-8") as file:
    listed = {r["youtube_id"]: r["upload_time_as_listed"] for r in csv.DictReader(file, delimiter="\t")}
S = {}
for name in ("OLD", "NEW"):
    S[name] = {}
    for r in csv.DictReader(open(f"{F}/{name}/analysis/videos.csv", encoding="utf-8")):
        if r["series"] == "unnamed":
            S[name].setdefault(int(r["season"]), []).append(r)
S["listed"] = {s: sorted(v, key=lambda r: listed[r["youtube_id"]]) for s, v in S["NEW"].items()}
sign = lambda r: r["char"] if len(r["char"]) == 1 else "*" if r["char"].startswith("ABC") else "."
colors = lambda v: np.array([[int(r[c]) for c in "rgb"] for r in v], float)
step = lambda x: np.abs(np.diff(x, axis=0)).mean()

print("T1. Mean color step between neighbors; copies: the same moves given to other videos of the season (200)")
better = [0, 0, 0]
for s, old in S["OLD"].items():
    if len(old) < 50:
        continue
    x, at = colors(old), {r["youtube_id"]: i for i, r in enumerate(old)}
    move = np.array([i - at[r["youtube_id"]] for i, r in enumerate(S["NEW"][s])])
    copies = [step(x[np.argsort(np.arange(len(x)) + rng.permutation(move), kind="stable")]) for _ in range(200)]
    f, l, n = (step(colors(S[o][s])) for o in ("OLD", "listed", "NEW"))
    better = [better[0] + (n < f), better[1] + (n < l), better[2] + (n < min(copies))]
    print(f"  season {s:2}: file {f:.2f}, listed {l:.2f}, better {n:.2f}; copies {min(copies):.2f} to {max(copies):.2f}")
print("  better order smoother than file, than listed, than all copies, in", better, "of 20 seasons")

print("T12. Season 20: the same sound twice in a row, against 5,000 shuffles")
for name in S:
    x = np.unique([r["audio_md5"] for r in S[name][20]], return_inverse=True)[1]
    c = [(np.diff(rng.permutation(x)) == 0).sum() for _ in range(5000)]
    print(f"  {name}: {(np.diff(x) == 0).sum()}; shuffled {np.mean(c):.1f}, middle 95% {np.percentile(c, 2.5):.0f} to {np.percentile(c, 97.5):.0f}")

print("T14. Season 23 by the time in the header")
head = {r["title"]: r["header time (UTC)"] for r in csv.DictReader(open("analysis/mnat-round2/links/season23-order.tsv"), delimiter="\t")}
first = [r["title"] for r in csv.DictReader(open("analysis/mnat-round2/links/season23-order.tsv"), delimiter="\t")]
row = {r["title"]: r for r in S["OLD"][23]}
print(f"  header order: step {step(colors([row[t] for t in first])):.2f}")
for name in S:
    t = [r["title"] for r in S[name][23]]
    after = dict(zip(t, t[1:]))
    print(f"  {name}: step {step(colors(S[name][23])):.2f}; {sum(a != b for a, b in zip(t, first))} videos at another place than by header, {sum(after.get(a) != b for a, b in zip(first, first[1:]))} other neighbors; times backwards by header {sum(head[a] > head[b] for a, b in zip(t, t[1:]))}")

print("T15. Texts in the order of posting")
black = lambda v: [r for r in v if (r["r"], r["g"], r["b"]) == ("0", "0", "0")]
for name in S:
    q = S[name]
    text = "".join(map(sign, q[2]))
    print(f"  {name}: first 100 sounds {text[:100]}\n     black in season 11 {''.join(map(sign, black(q[11])))}; seasons 18, 19, 24, 25: {' '.join(''.join(map(sign, q[s])) for s in (18, 19, 24, 25))}")
    place = [i for i, r in enumerate(q[9]) if r["number"] in ("662055", "458615")]
    print(f"     the pair of season 9: places {place} of {len(q[9])}; last video of season 17: {q[17][-1]['title']}; first of 7b: {q[7][270]['title']}")

print("T18. Words of five letters or more read straight along ten seasons, both ways, against 200 shuffled copies")
sys.path.insert(0, f"{F}/hunt-OLD/hunt/letters")
from words import base
words = {w for w in base if len(w) >= 5}
sizes = range(5, max(map(len, words)) + 1)
def found(texts):
    return [t[i:i + n] for t in texts for t in (t, t[::-1]) for i in range(len(t)) for n in sizes if i + n <= len(t) and t[i:i + n] in words]
for name in S:
    q = [S[name][s][270 if s == 7 else 0:] for s in (2, 3, 4, 5, 7, 8, 11, 13, 14, 16)]
    texts = ["".join(map(sign, v)) for v in q]
    hits = found(texts)
    c = [len(found(["".join(rng.permutation(list(t))) for t in texts])) for _ in range(200)] if name != "listed" else [0]
    print(f"  {name}: {len(hits)} words, the longest {sorted(hits, key=len)[-3:]}; shuffled {np.mean(c):.1f}, middle 95% {np.percentile(c, 2.5):.0f} to {np.percentile(c, 97.5):.0f}", flush=True)

print("T19. Reach of the search for clips in long videos: a made video in the better order, looked for with the list in the old order")
source = open("analysis/lost-frames/onedot.py", encoding="utf-8").read()
exec(source[source.index("def best"):source.index("def video")])
table = {n: dict(np.load(f"{F}/{n}/analysis/layout/tab.npz", allow_pickle=True)) for n in ("OLD", "NEW")}
for s in (4, 5, 6, 7, 10, 16, 17):
    part = {}
    for n, z in table.items():
        i = np.flatnonzero(z["season"] == s)
        part[n] = z["dy"][i] * 50 + z["dx"][i], z["mrgb"][i].astype(int), z["depth"][i] >= 15
    for n in ("OLD", "NEW"):
        place, color, deep = part[n]                                                           # the list
        p, c, d = part["NEW"]                                                                  # the video, 38 clips a second at 30 frames
        k = (38 * np.arange(int(len(p) * 30 / 38)) / 30).astype(int)
        top, speed, pairs, middle = best(np.where(deep, place, -2), color, np.where(d[k], p[k], -1), c[k])
        print(f"  season {s:2}, list {n}: fullest band {top}, middle {middle:.0f}, {'found' if top >= 20 and top >= 10 * max(middle, 1) else 'NOT FOUND'}", flush=True)
