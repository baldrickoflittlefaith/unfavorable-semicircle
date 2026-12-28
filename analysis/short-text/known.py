"""known.py RESULTS [survey|mp4] : did the survey see the texts already known in these soundtracks? Best readings near their known rate (known texts only)"""
import sys, json
from validate import A, LH, cl
K = {"CLEAN": (300, 100, 195, 200), "DUAL": (17.64,), "FEND": (100,), "FOND": (100,), "MAX_TEND": (100,), "QUOT": (100, 400), "CULLET": (300,)}; W = ("stabil", "hold", "test", "result", "GREET", "THERE", "ALWAYS", "MORE", "Estab", "Discon", "generat")
PART = sys.argv[2] if len(sys.argv) > 2 else "survey"
for k in "01":
    for l in open(sys.argv[1]+"/%s_%s.jsonl" % (PART, k)):
        r = json.loads(l); n = next((x for x in K if x in r["name"]), None)
        if not n: continue
        h = [x for x in r["hits"] if any(abs(x["R"]/f-1) < .01 for f in K[n])]; w = [x for x in r["hits"] if any(v in x["text"] for v in W)]
        print("%-22s %-6s kept %d, near a known rate %d, with a known word %d" % (r["name"][:22], r["copy"], len(r["hits"]), len(h), len(w)))
        for x in sorted(w or h, key=lambda x: -x["L"])[:2]: print("    R %.2f t %.2f side %s n %d L %.1f (mark %.0f) C %.2f (mark %.2f) %r" % (x["R"], x["t"], x["side"], x["n"], x["L"], LH[cl(x["n"])], x["C"], A[x["mode"]][cl(x["n"])], x["text"][:70]))
