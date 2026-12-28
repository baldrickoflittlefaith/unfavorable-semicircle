"""show.py OUT.jsonl [name part ...] : the strongest lines of each side and curve."""
import sys, json
for l in open(sys.argv[1]):
    r = json.loads(l)
    if sys.argv[2:] and not any(s in r["name"] or s == r["id"] for s in sys.argv[2:]): continue
    print(r["id"], r["name"], r["codec"], r["sr"], r["dur"])
    for s, v in r["sides"].items():
        for c in ("d2", "t2", "w4"): print("   %-4s%s K%d " % (s, c, v["K"]), "  ".join("%.2f:%.1f(%d)g%.0f" % (x[0], x[1], x[2], x[4]) for x in v[c][:7]))
