"""One line per picture from main.tsv, whole.tsv and limits.tsv   -> table.tsv"""
import csv
D = "analysis/copied-parts/"; rd = lambda f: [l.rstrip("\n").split("\t") for l in open(D + f)]
M, W, L = rd("main.tsv"), {r[0]: r for r in rd("whole.tsv") if r[1] == "pixels"}, {r[0]: r[1:] for r in rd("limits.tsv")}
JUDGE = {("BROTHER", "48"): "copy", ("BROTHER", "32"): "copy", ("BRING", "32"): "copy", ("RAPID", "48"): "parallel strips, no copy", ("CLEAN", "48"): "level streaks, no copy", ("BROAD", "48"): "two columns lit in the same rows, no copy"}
with open(D + "table.tsv", "w") as f:
    print("picture", "block side", "blocks judged", "best position", "move (rows, columns)", "blocks agreeing", "altered pictures at most", "passes", "looked at", "smallest side found in 6 of 8 (copy at full strength)", "128 pixels wide at half and quarter strength, of 8", "smallest share of pixels of a whole copy found in 6 of 8", sep="\t", file=f)
    for r in M:
        q = r[15:21] if len(r) > 15 else []; s = next((n for n, v in zip(("64", "96", "128", "160"), q) if v.isdigit() and int(v) >= 6), "none"); l = L.get(r[0], []); u = [p for p, v in zip(("50%", "25%", "12%", "6%"), l) if int(v) >= 6]
        print(r[0], r[1], r[2], ("mirrored, " if r[7].startswith("m") else "") + r[7].lstrip("m"), r[8], r[6], max(int(r[10]), int(r[11])), "yes" if r[14] == "PASS" else "no", JUDGE.get((r[0], r[1]), "-"), s, "/".join(q[4:6]), u[-1] if u else ("none" if l else "not tried"), sep="\t", file=f)
