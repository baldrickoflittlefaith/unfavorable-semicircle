"""judge.py SURVEY.jsonl LIST|- [HOWMANY] : the marks of CHECKS.txt. fwd-back forwards against the same backwards (control 1), then the leads. A repeating reading is judged on one unit."""
import sys, json, collections, zlib
names = {l.split("\t")[0]: l.rstrip("\n").split("/")[-1] for l in open(sys.argv[2], encoding="utf-8")} if sys.argv[2] != "-" else {}
R = [json.loads(l) for l in open(sys.argv[1])]; rows = [r for r in R if "side" in r]; clip = {r["row"]: r for r in R if "row" in r}
def share(t):
    """how much of a reading is new: 1 for text that doesn't repeat; by the distinct groups of five characters"""
    g = [t[i:i+5] for i in range(len(t)-4)]; return len(set(g))/max(1, len(g))
C = []
for r in rows:
    for c in r["c"]:
        if "fwd" in c: c = dict(c, id=r["id"], side=r["side"], at=round(r["t"]+c["t"], 2), db=r["db"], new=round(share(c["text"]), 2)); c["g"] = round(c["fwd"]*c["new"], 1); c["h"] = round(c["back"]*c["new"], 1); C.append(c)
print(len(rows), "sides of 32 s;", len({r["id"] for r in rows}), "sounds;", sum(len(r["c"]) for r in rows), "windows followed;", len(C), "to the triples")
for N in (64, 24):
    f = sorted((r["f%d" % N] for r in rows if "f%d" % N in r), reverse=True); b = sorted((r["b%d" % N] for r in rows if "b%d" % N in r), reverse=True); print("first look, windows of", N, ": highest forwards", f[:6], "backwards", b[:6], "; over the limit", sum(x > 8 for x in f), sum(x > 8 for x in b))
for lab, S in (("error 3 or less", [c for c in C if c["sg"] <= 3]), ("error 3 to 6", [c for c in C if 3 < c["sg"] <= 6])):
    print("\n==", lab, len(S)); print("   highest back - fwd (after the share that is new):", sorted((round(c["h"]-c["g"], 1) for c in S), reverse=True)[:6])
    for c in sorted(S, key=lambda c: c["h"]-c["g"])[:int(sys.argv[3]) if len(sys.argv) > 3 else 25]: print("  %6.1f fwd %5.0f back %5.0f new %.2f err %.2f sure %.2f R %9.3f %s %s %s s %d dB n%d |%s" % (c["g"]-c["h"], c["fwd"], c["back"], c["new"], c["sg"], c["sure"], c["R"], names.get(c["id"], c["id"])[:22], c["side"], c["at"], c["db"], c["n"], c["text"][:110]))
