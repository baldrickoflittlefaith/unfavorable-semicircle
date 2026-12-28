"""rows.py WORK OUTDIR : sensitivity.tsv (faintest level found in 90 % of 40 places), frames looked at, and rows for coverage.tsv."""
import sys, re; D, O = sys.argv[1]+"/", sys.argv[2]+"/"; L = {}
for f in ("plantall-0.tsv", "P2/plantall-0.tsv"):
    for l in open(D+f): v = l.rstrip("\n").split("\t"); L[v[0]] = dict(kind=v[1], lim=float(v[3]), s=[None if a == "None" else int(a) for a in v[4:7]], odd=float(v[8]), tab=v[9])
for l in open(D+"plantclips.txt"):
    v = l.rstrip("\n").split("\t")
    if len(v) > 5: L[v[0]] = dict(kind="clips", lim=float(v[1].split()[1]), s=[None if a == "None" else int(a) for a in re.search(r"\[(.*)\]", v[4]).group(1).split(", ")], odd=0, tab=v[5])
o = open(O+"sensitivity.tsv", "w"); o.write("# Test cases made by this project, each in one frame, laid on before compression. The faintest of 3, 5, 10, 20, 40, 80, 120 levels that passes in at least 90 % of 40 places. 'no': none does. 'flat change': a square of 12 pixels in flat videos and clips, the whole frame in videos with a picture.\nvideo or group\tkind\tlimit in force\tword\tdrawing\tflat change\tnote\tall shares\n")
for n, q in L.items(): o.write("\t".join([n, q["kind"], "%.2f" % q["lim"]]+["no" if a is None else str(a) for a in q["s"]]+["many frames without a test case pass too: not valid" if q["odd"] > .05 else "", q["tab"]])+"\n")
SL = "test-log-pictures#is-anything-laid-into-single-frames-of-the-videos"
M = {"BRILL 49999 (long)": "BRILL 49999", "The 10 April series": "April 10 Twitter series", "SQEN and RESQEN": "SQEN", "DDR DONE": "DDR_DONE", "Season 7a": "Season 7", "Season 7b": "Season 7", "♐ (nameless)": "DELOCK"}
for k in "EL RIA LEE CAB MUL NIL POINT FMI".split(): M[k] = k+" series"
PART = {"BRILL": "40 of 918 frames that pass", "SQEN and RESQEN": "SQEN", "CAB": "40 of 107 frames that pass", "LEE": "40 of 106 frames that pass", "MUL": "40 of 327 frames that pass", "POINT": "40 of 340 frames that pass"}
c = open(O+"coverage-rows.tsv", "w"); miss = []
for l in open("analysis/coverage/videos.tsv").read().split("\n")[1:]:
    if not l: continue
    n = l.split("\t")[0]; q = L.get(M.get(n, n))
    if n == "♐ (nameless)": st, note = "undecided", "The two frames that pass show its own bars. How faint a picture could be seen was not measured"
    elif q is None: miss.append(n); continue
    elif q["odd"] > .05: st, note = "undecided", "The video changes too much: many of its own frames pass as well"
    elif q["s"][0] is None or q["s"][1] is None: st, note = "undecided", "Nothing seen, but a word or a drawing laid in by this project is not found reliably either"
    else: st, note = "nothing found", "One frame only. A word of five letters is found from %d levels of 255, a small drawing from %d" % tuple(q["s"][:2])+{"LOCUS": ". In LOCUS 4 from 80 and 40", "MOTH": ". In MOTH 20 from 80 and 40", "BRING": ". The MP4 copy shows less"}.get(n, "")
    c.write("%s\todd-frame\t%s\t%s\t%s\t%s\n" % (n, st, PART.get(n, ""), SL, note))
print("no row (not held, or not run):", miss)
