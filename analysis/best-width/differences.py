"""Where does the calculated width differ from the old default by more than one column over the height of the picture?
   python3 -B analysis/best-width/differences.py > analysis/best-width/differences.tsv      (project folder; reads everything-*.tsv)
The size of the difference is the tilt: (old - calculated) x number of rows, in columns. Beyond one row it only means "another width".
BROTHER of the third channel is marked as wrong: its repeats and its size, 512 x 512, are proven, and its lines at 45 degrees mislead the method."""
import csv, glob
PROVEN = {"one-offs/lock": 197.368, "one-offs/relock": 197.368, "one-offs/brill-49999-long": 789.474, "one-offs/coef": 99.6, "one-offs/rate": 128,
          "one-offs/form-0": 1664, "one-offs/form-1": 1664, "one-offs/form-2": 1664, "series/breadth-0": 1214.118}
print("name\tframes\tnew in 30\told width\twhere from\tcalculated\tword\ttilt, columns\tverdict")
seen = 0
for path in sorted(glob.glob("analysis/best-width/everything-*.tsv")):
    for r in csv.DictReader(open(path), delimiter="\t"):
        seen += 1
        if r["word"] == "none" or abs(float(r["tilt of that width"])) <= 1:
            continue
        name, width, tilt, frames = r["name"], float(r["width"]), float(r["tilt of that width"]), int(r["frames"])
        rows = frames / width
        once = r["new in 30"] != "all"
        truth = None if once else PROVEN.get(name)
        if name.startswith(("brine/", "series/numbered-")): truth = 540.54
        if name.startswith("series/clean-"): truth = 495.484
        if name.startswith("series/brother"): truth = 512 if once else 512 * 30 / 23
        if name.startswith("series/broad"): truth = 1000
        if name.startswith("series/fond") and "-" not in name: verdict = "calculated width right for the joined list, each video begins 1 frame late; the composite maker shows single videos only"
        elif truth:
            miss = (width - truth) * rows
            verdict = f"calculated width right (known {truth:.3f}, tilt {miss:+.1f})" if abs(miss) <= 1 else f"CALCULATED WIDTH WRONG or less exact (known {truth:.3f}, tilt {miss:+.1f})"
        elif name in ("series/numbered", "series/clean"): verdict = "calculated width right for the joined list" if name == "series/clean" else "joined out of order, not a picture"
        elif r["word"] == "clear": verdict = "rows line up clearly; no picture is claimed"
        else: verdict = f"{r['word']}: not certain"
        print(name, r["frames"], r["new in 30"], r["opens at"], r["kind"], f"{width:.3f}", r["word"], f"{tilt:+.1f}" if abs(tilt) < width else "another width", verdict, sep="\t")
