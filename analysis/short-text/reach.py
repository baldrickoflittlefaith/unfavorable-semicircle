"""reach.py RESULTS : smallest known text found, by rate (five new trials a cell, AAC, other side alike), and all soundtracks done again"""
import sys, json, collections, os
from validate import hit, agree
D = sys.argv[1]; T = collections.defaultdict(list); P = collections.defaultdict(list); RS = (50, 100, 300, 1000, 3000, 8000, 12000)
for l in open(D+"/reach9.jsonl"):
    r = json.loads(l); hs = [h for h in r["hits"] if hit(h)]; T[r["way"], r["n"], r["R"]].append(any(agree(h, r) >= .8 for h in hs)); P[r["way"], r["n"], r["R"]].append(any(r["t"]-10/r["R"]-.02 < h["t"] < r["t"]+(r["n"]+10)/r["R"]+.02 for h in hs))
print("passed both marks and at least 80 % of the letters right (in brackets: the place found, whatever the reading), of trials; rates", RS)
for w in ("soxr", "step"):
    for n in (15, 30, 60, 100, 200): print("%-5s %4d  " % (w, n), "  ".join("%d(%d)/%d" % (sum(T[w, n, R]), sum(P[w, n, R]), len(T[w, n, R])) for R in RS))
    print("  smallest length with 4 of 5:", {R: next((n for n in (15, 30, 60, 100, 200) if sum(T[w, n, R]) >= .8*len(T[w, n, R])), None) for R in RS})
if os.path.exists(D+"/survey_again.jsonl"):
    A = [json.loads(l) for l in open(D+"/survey_again.jsonl")]; print("done again:", len(A), [(r["name"], r["rows"], [(h["t"], h["R"], h["n"], h["L"], h["C"], h["miss"]) for h in r["hits"] if hit(h)]) for r in A])
