"""slots.py   Section 1 and 4a: writes slots.tsv, one row for each character.   python3 -B slots.py > slots.txt"""
import csv, collections
from layout import *
A = os.path.join(H, ".."); C = list(csv.DictReader(open(A + "/poem-page/characters.tsv", encoding="utf-8"), delimiter="\t")); mark = {i: k for k, i in enumerate(IDX)}
unread = 0
with open(H + "/slots.tsv", "w", encoding="utf-8") as f:
    f.write("number\tline\tcharacter\tread as\tblocks after it\tblanks in them\tcertainty of the character\tcopies with this mark\n")
    for i, c in enumerate(T):
        k = mark.get(i); b = ""
        if i < M - 1:
            s = STEP[i]; both = BL[s]
            if REM[s] == 1: b = str(both)
            elif both == 0: b = "0"
            elif both == 2: b = "1"
            else: b = "%d on both sides of the space, division not readable" % both; unread += i == IDX[s]
        n = sum(C[k][q] not in ("", "None") for q in ("FEND 12", "FOND right", "MAX TEND")) if k is not None else ""
        f.write("\t".join(map(str, [i + 1, T[:i].count("\n") + 1, vis(c), vis(RD[k]) if k is not None else "blank", b, 235 * int(b) if b.isdigit() else "", P[k]["certainty"] if k is not None else "from the distance", n])) + "\n")
print("characters", M, "| marks", len(P), "| steps", len(REM), "| copies with a value, by mark:", dict(collections.Counter(sum(c[q] not in ("", "None") for q in ("FEND 12", "FOND right", "MAX TEND")) for c in C)))
print("certainty of the marks:", dict(collections.Counter(p["certainty"] for p in P)))
print("steps over a space:", REM.count(2), "| of these with one block, side not readable:", sum(r == 2 and b == 1 for r, b in zip(REM, BL)), "| with more than two:", sum(r == 2 and b > 2 for r, b in zip(REM, BL)))
print("marks lying on a space, which show both sides:", sum(T[i] == " " for i in IDX))
print("blocks of the poem in all:", sum(BL), "| steps whose distance is not 1 or 2 and a multiple of 235:", sum(r not in (1, 2) for r in REM))
R = list(csv.DictReader(open(A + "/poem-scatter/table.tsv", encoding="utf-8"), delimiter="\t"))
off = [r for r in R if r["number on the poem's path"] == "" and r["certainty"] != "edge"]; print("scattered marks in the joined table:", len(off))
# the page: FOND holds 121,787 bytes (page_ends.txt); a symbol of n bytes is one character
extra = sum(int(r["bytes"]) - 1 for r in R); total = 121787 - extra; before = PL[0] + 2
print("characters of the page:", total, "| before the first letter:", before, "| after the last full stop:", total - before - 1 - (PL[-1] - PL[0]))
