"""python -B lists.py WORK      writes WORK/all.tsv and WORK/sample.tsv (60 clips a series at even steps). From the project folder."""
import sys, glob, os, re, csv, collections
W = sys.argv[1]; T = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/"; R = []
have = {}
for k in ("original", "brill"):
    for f in os.listdir("archive-org/first-channel-clips/" + k):
        if f.endswith((".mp4", ".mkv", ".webm")): have[re.sub(r"(\.f\d+)?\.\w+$", "", f)[-11:]] = f"archive-org/first-channel-clips/{k}/{f}"
used = set(); lost = 0
for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")):
    f = have.get(r["youtube_id"])
    if not f: lost += 1; continue
    used.add(f); R.append(("BRILL" if r["series"] == "brill" else "S" + r["season"].zfill(2), int(r["order"]), f))
rest = [f for f in have.values() if f not in used]; print("rows of videos.csv without a file", lost, "; files not in it", len(rest), rest[:5])
R += [("other-first", i, f) for i, f in enumerate(sorted(rest))]
for s in "EL RIA LEE CAB MUL NIL".split():
    for f in glob.glob(T + s + " series/*.mp4"): R.append((s, int(re.search(s + r" (\d+)", f.split("/")[-1])[1]), f))
P = sorted(glob.glob(T + "POINT series/*.mp4")); R += [("POINT", i, f) for i, f in enumerate(P)]
R += [("APRIL10", int(re.search(r"(\d+)", f.split("/")[-1])[1]), f) for f in glob.glob(T + "April 10 Twitter series/*.mp4")]
R += [("FMI", int(re.search(r"FMI (\d+)", f)[1]), f) for f in glob.glob(T + "FMI series/*.mp4")]
R += [("BRILL500", int(re.search(r"BRILL (500\d\d)", f)[1]), f) for f in glob.glob("archive-org/unfavorablesemicircle_201912/youtube2/*BRILL 500??-*.webm")]
D = collections.defaultdict(list); [D[r[0]].append(r) for r in sorted(R)]
a, b = open(W + "/all.tsv", "w"), open(W + "/sample.tsv", "w")
for s, v in D.items():
    k = range(len(v)) if len(v) <= 60 else [round(i * (len(v) - 1) / 59) for i in range(60)]
    for r in v: a.write("%s\t%d\t%s\n" % r)
    for i in k: b.write("%s\t%d\t%s\n" % v[i])
    print(s, len(v), "held, sample", len(k))
