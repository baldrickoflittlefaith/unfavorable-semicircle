"""Gathers the known cases of the five runs in one table, the failures first.   python3 -B analysis/best-width/table.py > analysis/best-width/table.tsv   (project folder)"""
import re
rows = []
for run, what in (("design", "used in the design"), ("films-design", "used in the design, made film"), ("aside", "kept aside, first version"), ("films-aside", "kept aside, first version, made film"), ("fresh", "kept aside, second version"), ("films-fresh", "kept aside, second version, made film")):
    for line in open(f"analysis/best-width/{run}.txt"):
        parts = [p.strip() for p in line.rstrip("\n").split(" | ")]
        if len(parts) < 4:
            continue
        new = re.match(r"(\S+) (\w+) (\S+) \(scrambled (\S+)\) tilt (\S+) (\S+) (\S+)", parts[2])
        old = re.match(r"old (\S+) tilt (\S+) (\S+) (\S+), whole (\S+) tilt (\S+)", parts[3])
        if new and old:
            rows.append((new[6] == "RIGHT", new[7] == "STRAIGHT", [parts[0], what, parts[1], new[1], new[2], new[3], new[4], new[5], "yes" if new[6] == "RIGHT" else "NO", "yes" if new[7] == "STRAIGHT" else "NO", old[1], old[2], "yes" if old[3] == "RIGHT" else "NO", "yes" if old[4] == "STRAIGHT" else "NO", old[5], old[6]]))
print("case\tset\ttrue width\tnew width\tword\tscore\tscrambled\ttilt, columns\tright\tstraight\told width\told tilt\told right\told straight\told whole width\tits tilt")
for _, _, r in sorted(rows, key=lambda r: r[:2]):
    print(*r, sep="\t")
