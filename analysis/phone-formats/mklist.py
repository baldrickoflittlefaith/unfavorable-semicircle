"""mklist.py PROJECT > list.tsv: which soundtracks are tested, and why. group: unidentified / known (what it is) / no (voice, speech, music)."""
import sys, os, re
P = sys.argv[1]; L = [l.rstrip("\n").split("\t") for l in open(P+"/analysis/depth-elsewhere/list.tsv")]; I = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(P+"/analysis/sound-files/items.tsv")}
U = ["RESET_STRANGE_YD", "HOLDOUT.webm", "544105-", "BRILL 49999-D9", "RELOCK-", "LONE-", "WINGSET-", "LIMIT-lWOQ1qEzM0c.mp4", "SQEN.mp4", "RESQEN-", "BRINE 11-", "BRINE 5-", "FOND 0-", "FEND 10-", "LOVE-", "JALVINSACH-", "RECOVER-", "♐BROTHER 0-", "⊕ BROTHER 0-", "SLIM 0-", "SLIM 1-", "LOCUS 0-", "LOCUS 12-", "CRIMP-", "CLEAN 0-", "CLEAN 1-", "FOLD-", "UPRIGHT-", "DIAGONAL-", "MOTH 0-", "MOTH 10-", "GOLDEN-", "DUAL 0-", "DUAL 9-", "HULL-", "BROAD 0-", "BROAD 4-", "LANYARD-", "BRING-XmpxptOVfi4.mp4", "PER-", "RATE.webm", "BELT 0.mp4", "BELT 10.mp4", "♐PORT", "♐RUN", "♐NODE", "♐COEF", "♐NEO", "♐DIFF.", "♐GEN", "♐ROOT", "♐REVI", "DDR_DONE", "ZUFCHO-VV", "RAPID-", "RETIO-", "REDLOC-", "984586", "199018", "832347", "223900", "859927", "MAX_TEND", "574016", "vOra5i8zTsE", "UY7M225eQ8A", "_rWvYAIGyHo", "dlF3CK1TgOM", "Zi-uLgHqHm0", "FC3TFXtwRKo", "ti-dVW442Q4", "U4GtoIUQeYo", "r9Fsa2TjMXA", "gBwAFDbvBgs", "AxUNUKdJ1eI"]
K = {"HARVEST-": "VOX layer at 5,000", "♐LOCK-P5": "GSM on the right, bytes on the left", "621998": "GSM", "781246": "GSM", "917263": "Unreal file, 16-bit-like, 5,000", "FORM 0": "picture file", "CULLET": "text", "318834": "same file as 621998, plain"}
N = ["CREM-", "DELOCK-", "MOONLIGHT", "♐CAB 0 ", "♐CAB 1000", "BRILL 21035", "BRILL 21040", "BRILL 21085", "BRILL 26-", "BRILL 13-", "Testmp31", "101009", "101279", "alphabet"]
done = set()
def add(k, g, why=""):
    r = [r for r in L if k in r[4].split("/")[-1]]
    if not r: print("not held:", k, file=sys.stderr); return
    r = r[0]
    if r[0] in done or not os.path.exists(P+"/"+r[4]): return
    done.add(r[0]); print(r[0], g, why or k.strip("-♐ ."), r[1], r[2], r[4], sep="\t")
for k in U: add(k, "unidentified")
for k, w in K.items(): add(k, "known", w)
for k in N: add(k, "no")
for r in L:
    i = I.get(r[0])
    if i and "CLIP" in i[5] and re.search(r"\bs(12|21|15)\b", i[5]) and r[0] not in done and os.path.exists(P+"/"+r[4]): done.add(r[0]); print(r[0], "unidentified" if " s15 " not in i[5] or "838362" in i[5] else "known", i[5], r[1], r[2], r[4], sep="\t")
