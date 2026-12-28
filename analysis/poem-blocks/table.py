"""table.py   Writes steps_table.tsv, one row for each of the 609 steps, and counts how the unit rule fits.   python3 -B analysis/poem-blocks/table.py > analysis/poem-blocks/table.txt"""
import random
from common import *
C = {int(r["n"]): r for r in csv.DictReader(open(A + "/poem-page/characters.tsv", encoding="utf-8"), delimiter="\t")}
print("marks", len(P), "steps", len(D), "| first place", PL[0], "+ sum of steps", sum(D), "= last place", PL[-1], "| characters of the text string", len(TEXT))
bad = [(k, vis(c), vis(TEXT[i])) for k, (c, i) in enumerate(zip(RD, IDX)) if c != TEXT[i]]; print("marks that differ from the adopted text (number, read, adopted):", bad)
print("places in characters.tsv the same:", sum(int(C[k]["byte"]) >= PL[k] for k in range(610)), "| byte minus place grows from", int(C[0]["byte"]) - PL[0], "to", int(C[609]["byte"]) - PL[609])
print("steps, (places, blocks):", sorted(collections.Counter(zip(REM, BL)).items()))
ln = lambda i: TEXT[:i].count("\n") + 1; col = lambda i: i - TEXT.rfind("\n", 0, i)
with open(H + "/steps_table.tsv", "w", encoding="utf-8") as f:
    f.write("step\tplace\tfrom\tto\tadopted from\tadopted to\tplaces moved\tblocks\tfull or short\tline\tplace in line\tword\tunit\tseconds in FEND 12\tseconds in FOND 0\tseconds in MAX TEND\tcertainty from\tcertainty to\n")
    for k in range(609):
        t = int(C[k + 1]["byte"]) / 100; i, j = IDX[k], IDX[k + 1]
        f.write("\t".join(map(str, [k + 1, PL[k + 1], vis(RD[k]), vis(RD[k + 1]), vis(TEXT[i]), vis(TEXT[j]), REM[k], BL[k], "full" if BL[k] >= REM[k] else "short", ln(j), col(j), UOF[j] + 1, vis(word(UOF[j])), "%.2f" % t, "%.2f" % (t + 87.31), "%.2f" % (t + 87.35), P[k]["certainty"], P[k + 1]["certainty"]])) + "\n")
S, two = slots(); viol = []; amb = 0
def check(blocks):
    """steps that break the unit rule t"""
    v = []; s = {}
    for k, (r, b) in enumerate(zip(REM, blocks)):
        i = IDX[k]
        if r == 1: s[i] = (b, k)
        else: s[i + 1] = (1 if b >= 1 else 0, k); s[i] = (1 if b >= 2 else 0, k)      # the block between units is served first
    for u, (a, e) in enumerate(UNITS):
        off = False
        for i in range(a, e - 1):
            b, k = s[i]
            if TEXT[i] == "\r" and b: v.append((k, "CR LF parted")); continue
            if b and off: v.append((k, "block after a missing block"))
            if not b: off = True
        if e - 1 in s and not s[e - 1][0]: v.append((s[e - 1][1], "no block between units"))
    return v, s
v, s = check(BL); print("\nUNIT RULE t: steps that break it:", len(set(k for k, _ in v)))
for k, w in v: print("   step", k + 1, w, "|", vis(TEXT[max(0, IDX[k] - 8):IDX[k] + 1]) + "|" + vis(TEXT[IDX[k] + 1:IDX[k] + 9]), REM[k], BL[k])
print("steps with more blocks than slots:", [(k + 1, vis(TEXT[max(0, IDX[k] - 6):IDX[k] + 1]) + "|" + vis(TEXT[IDX[k] + 1:IDX[k] + 7]), REM[k], BL[k]) for k in range(609) if BL[k] > REM[k]])
rnd = random.Random(1); one = [b for r, b in zip(REM, BL) if r == 1]; tw = [b for r, b in zip(REM, BL) if r == 2]; res = []
for _ in range(1000):
    rnd.shuffle(one); rnd.shuffle(tw); a, b = iter(one), iter(tw); res.append(len(set(k for k, _ in check([next(a) if r == 1 else next(b) for r in REM])[0])))
print("the same count in 1,000 shuffles A: least", min(res), "middle", sorted(res)[500])
print("the four marks on spaces (blocks before, blocks after):", [(vis(TEXT[i - 7:i + 1]) + "|" + vis(TEXT[i + 1:i + 5]), S[i - 1], S[i]) for i in range(1, len(TEXT)) if TEXT[i] == " " and i in IDX])
print("CR|LF:", collections.Counter(S[i] for i in range(len(TEXT) - 1) if TEXT[i] == "\r"), " LF|next:", collections.Counter(S[i] for i in range(len(TEXT) - 1) if TEXT[i] == "\n"))
print("\nthe units as chunks (| = one block, a number = that many blocks):")
out = ""
for i, c in enumerate(TEXT):
    out += c if c not in "\r" else ""
    if i in s: b = s[i][0]; k = s[i][1]; out = out[:-1] + vis(c) if c in "\r\n " else out; out += "" if not b else ("|" if BL[k] <= REM[k] else "{%d}" % (BL[k] if REM[k] == 1 else BL[k] - 1)); out += "\n" if c == "\n" else ""
print(out)
