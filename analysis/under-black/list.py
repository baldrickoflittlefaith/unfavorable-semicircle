"""Writes videos.tsv: every video to be counted, how much of it, and its group. Run from the project folder: python3 analysis/under-black/list.py
Clip series are sampled at random with a fixed seed: 40 clips of each season, 80 of BRILL, 40 of each series on Twitter."""
import csv, glob, os, random
R = random.Random(20261225); out = []; T = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/"; HOUR, THIRD = 108000, 36000  # frames
def add(group, files, first=""):
    for f in files: out.append((group, os.path.basename(f), first, f))
vid = lambda d: sorted(f for f in glob.glob(d) if f.endswith((".mp4", ".webm", ".mkv")))
add("first channel, single", vid("one-offs/first-channel/*") + vid(T + "First Youtube/*/*"))
add("second channel, single", vid("one-offs/second-channel/*") + vid("one-offs/ot-channel/*"))
add("Stabilitory Newing", vid("one-offs/stabilitory-newing/*") + vid("stabilitory-newing-BELT/*") + vid("stabilitory-newing-BROTHER/*"))
Y2 = "archive-org/unfavorablesemicircle_201912/youtube2/"
for f in vid(Y2 + "*"):
    n = os.path.basename(f).lstrip("♐").strip(); s = n.split(" ")[0] if n[0].isalpha() else "numbered"
    if s != "BERING": add("second channel, " + s, [f], "" if s in ("BROAD", "BROTHER", "CLEAN", "numbered") else THIRD if s in ("MOTH", "LOCUS", "DUAL", "SLIM") else HOUR)
add("second channel, BRINE", vid("archive-org/unfavorable-semicircle-archive/extracted-brine-mp4/*"))
add("third channel", vid(T + "Third YouTube/*") + vid(T + "Third YouTube/*/*"), THIRD)
add("Twitter, single", vid(T + "Twitter/*") + vid(T + "Twitter/*/*DEPTH*"))
for d in sorted(glob.glob(T + "Twitter/*/")):
    v = vid(glob.escape(d) + "*"); add("Twitter, " + os.path.basename(d[:-1]), v if len(v) <= 40 else sorted(R.sample(v, 40)))
row = [r for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8"))]
for s in [str(i) for i in range(1, 26) if i != 17] + ["", "17"]:
    v = [r["path"] for r in row if r["season"] == s and os.path.exists(r["path"])]; n = 80 if s == "" else 40
    add("season " + s if s else "BRILL", v if len(v) <= n else sorted(R.sample(v, n)))
seen = set(); keep = [o for o in out if not (o[3] in seen or seen.add(o[3]))]
with open("analysis/under-black/videos.tsv", "w", encoding="utf-8") as f:
    f.write("group\tname\tframes read (empty: all)\tfile\n"); f.writelines("\t".join(map(str, o)) + "\n" for o in keep)
