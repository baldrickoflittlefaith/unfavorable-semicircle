"""Puts the pairs run again in place of the same lines of the old tables of the searches A and B.   PY -B analysis/leaning/merge.py OUT     then corrected.py through run_on_exact.py OUT"""
import csv, gzip, sys
for f in ("search_a", "search_b"):
    p = f"analysis/leaning/{sys.argv[1]}/{f}.tsv"; N = list(csv.DictReader(open(p), delimiter="\t")); key = lambda r: tuple(r.get(c, "") for c in ("laid", "shape", "window", "upon", "shape2", "kind", "ratio" if f == "search_b" else "window")); O = {key(r): r for r in csv.DictReader(gzip.open(f"analysis/shared-sources/{f}.tsv.gz", "rt"), delimiter="\t")}
    both = [(float(O[key(r)]["score"]), float(r["score"]), r) for r in N if key(r) in O]; new = [r for r in N if key(r) not in O]; print(f, "| lines run again", len(N), "| of them in the old table", len(both), "| old lines", len(O), "| with BROTHER or CLEAN not run again", sum(bool({r["laid"], r["upon"]} & {"BROTHER", "CLEAN"}) for r in O.values()) - len(both), "| largest change up %.2f, down %.2f" % (max(b - a for a, b, _ in both), min(b - a for a, b, _ in both)))
    for a, b, r in sorted(both, key=lambda t: -t[1])[:6]: print("   %.2f -> %.2f" % (a, b), r["laid"], "on", r["upon"], r["kind"])
    O.update({key(r): r for r in N}); w = csv.DictWriter(open(p, "w"), N[0].keys(), delimiter="\t"); w.writeheader(); w.writerows(O.values())
