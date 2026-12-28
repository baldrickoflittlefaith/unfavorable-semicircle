"""Do the browser and tools/best_width.py agree?   python3 -B analysis/best-width/compare_browser.py > analysis/best-width/agreement.txt   (project folder; browser-*.tsv from agree.mjs, everything-*.tsv from everything.py)"""
import csv, glob
python = {}
for path in glob.glob("analysis/best-width/everything-*.tsv"):
    for r in csv.DictReader(open(path), delimiter="\t"):
        if r["new in 30"] == "all":
            python[r["name"]] = (r["width"], r["word"], r["frames"])
n = same = words = found = 0
seconds, pauses, rate = [], [], []
for path in sorted(glob.glob("analysis/best-width/browser-*.tsv")):
    for line in open(path):
        name, width, word, _, _, _, took, pause = line.rstrip("\n").split("\t")
        p = python[name]
        n += 1
        ok = (width == "-" and p[0] == "-") or (width != "-" and p[0] != "-" and abs(float(width) - float(p[0])) <= .001)
        same += ok
        words += word == p[1]
        if not ok or word != p[1]:
            print(f"differs: {name}: browser {width} {word}, Python {p[0]} {p[1]}")
        seconds.append((float(took), name)); pauses.append((float(pause), name))
        if int(p[2]) >= 900000:
            rate.append(float(took) / int(p[2]) * 1e6)
print(f"{n} lists. Same width to 0.001: {same}. Same word: {words}.")
print(f"Longest time {max(seconds)[0]} s ({max(seconds)[1]}). Lists of 900,000 frames and more: {min(rate):.1f} to {max(rate):.1f} s for a million frames, middle {sorted(rate)[len(rate)//2]:.1f}. Longest step {max(pauses)[0]:.0f} ms ({max(pauses)[1]}).")
