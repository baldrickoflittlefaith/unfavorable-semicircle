"""Season 11's one red (mnat: 77 clips of #ED1C24, which is 237, 28, 36): in which seasons is a colour within 3 levels of it?  Rival: a red shared by many seasons.
  python3 -I season11_red.py analysis/videos.csv"""
import csv, sys, collections
R = [r for r in csv.DictReader(open(sys.argv[1], encoding="utf-8")) if r["series"] == "unnamed" and r["r"]]
f = lambda r: tuple(int(r[k]) for k in "rgb")
near = lambda t: [r for r in R if max(abs(a - b) for a, b in zip(f(r), t)) <= 3]
print("videos with a colour:", len(R), "; in season 11:", sum(r["season"] == "11" for r in R))
for name, t in (("red 237, 28, 36", (237, 28, 36)), ("green 0, 255, 0", (0, 255, 0)), ("blue 0, 0, 255", (0, 0, 255))):
    q = near(t); print(name, "within 3 levels, by season:", dict(collections.Counter(r["season"] for r in q)), "; stored values:", collections.Counter(map(f, q)).most_common(3))
