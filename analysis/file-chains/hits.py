"""hits.py RESULT.tsv ...: the HITs, one line for each soundtrack, text and reading (the best place in the step), with the marks of CHECKS.txt; also how many readings were scored."""
import sys, csv, collections, pathlib; from texts import SMOOTH
def when(r):      # "at value" counts within the series: every 2nd, 3rd or 4th value
    k, a = (int(r["series"][6]), int(r["series"][-1])-1) if r["series"][:6] == "every " and r["series"][6].isdigit() else (1, 0); return float(r["start"])+(int(r["at value"])*k+a)/float(r["rate"])
for f in sys.argv[1:]:
    B = {}; n = collections.Counter(); own = 0; sm = collections.Counter()
    for r in csv.DictReader(open(f), delimiter="\t", quoting=3):
        own += 1
        if r["result"] != "HIT" or float(r["spread"]) < 8: continue
        if any(w in r["text"] for w in SMOOTH): sm[r["id"]] += 1; continue      # ramps and steps: only counted (CHECKS.txt)
        k = (r["id"], r["side"], r["rate"], r["text"], r["reading"], r["direction"], round(when(r), 1)); n[k] += 1
        if k not in B or float(r["miss/spread"]) < float(B[k]["miss/spread"]): B[k] = r
    b = f[:-4]+"_best.tsv"; m = [l.split("\t") for l in open(b)] if pathlib.Path(b).exists() else []
    print(f, "| soundtracks", len({l[0] for l in m}), "sides and rates", len(m), "| scores (text x reading x series x place)", sum(int(l[3]) for l in m), "| written (miss under a quarter of the spread)", own, "| HITs", len(B), "| smooth texts, not counted:", sum(sm.values()), "in", len(sm), "soundtracks")
    names = {l[0]: l[-1].strip() for l in m}
    for k, r in sorted(B.items(), key=lambda t: (t[0][0], float(t[1]["miss/spread"]))): print("  ", names.get(k[0], k[0])[:28], k[0], r["side"], r["rate"], "|", r["series"], r["direction"], "|", r["text"], "|", r["reading"], "| at %.1f s, value %s | miss %s of %s = %s, scale %s, next %s, mixtures %s" % (when(r), r["at value"], r["miss"], r["spread"], r["miss/spread"], r["scale"], r["next best miss"], r["mixtures smallest"]))
