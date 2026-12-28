"""final.py TABLE.tsv FINAL.tsv : one row a sound: the detector's best line and the final word after the tests of CHECKS.txt."""
import sys, re, csv, collections
W = [(r"LOCUS \d|ROOT", "known file", "360 (line at 180)"), (r"BRINE \d|BRINE0|^(347862|254167|953125|537539|544105|629096|160096|113450|673624|260265)-", "known file", "5,000"), ("BRILL 49999-D9", "known file", "2,400"), ("♐CLEAN", "known text", "300 right, 100 left"), ("CULLET", "known text", "300 (line at 300 not among the 40 strongest)"), ("FEND 1", "known text", "100"), ("MAX_TEND", "known text", "100"), ("QUOT", "known text", "100"), ("LOCK-P5", "known files", "5,000 left, 650 right"), ("HULL", "known, very likely a file", "1,829.75"), ("BROAD", "known, very likely a file", "4,419.20; fours over the whole length"), ("HOLDOUT|RESET", "known", "5,000"), ("HARVEST-", "known file", "5,000"), ("SLIM", "known file, right side", "285"), ("917263|841840", "known file", "5,000"),
 ("DUAL", "NEW, proven rate; a recording fits", "5,000.000"), ("BERING", "NEW, proven rate; third party's video", "5,512.000"), ("LOYAL", "NEW, likely rate; song named by ear, slowed", "7,285.675"), ("PER-", "NEW, likely rate; kind unknown", "9,669.334"), ("JALV", "NEW, proven rate; slowed recording", "933.5705"),
 ("LONE", "not a rate: twice a tone of 1,294.000 Hz, overloaded", "2,588 withdrawn"), ("GOLDEN", "repeated pieces of 36.64 ms; source not looked at", "multiples of 27.29"), ("DIAGONAL", "not shown", "802.2 (no fall, phase 0.72 to 0.84)"), ("^SQEN", "not shown", "11,087.55 (3 of 6 stretches)"), ("N_ BRILL", "none; the usual voice", ""), ("RESQEN|RAPID|BRING|LIMIT|UPRIGHT|CREM|RETIO|LOVE|REDLOC|DELOCK|MOTH|NODE|COEF|DIFF|CFO|BREADTH", "none", ""), ("RECOVER", "tones and a loop; no rate", ""), ("RUN.mp4", "a tone of 1,202.93 Hz with overtones; no rate", ""), ("FOLD", "none; 15th overtone of the buzz of 123.37", ""), ("WINGSET|LANYARD", "none; traces of MP3 storage (multiples of 38.28)", ""), ("GEN.mp4", "none; sound coder (4,134.375)", ""), ("RELOCK", "records", "61.000 and its multiples"), ("CRIMP", "known list; pulse every 60 ms", ""), ("NEO|PORT", "not one phase; no rate shown", ""), ("FORM", "known file at 44,100, slowed", "out of range"), ("BROTHER|BELT|RATE", "", ""), ("FOND", "left none; right is a click train", ""), ("FEND 0|STEM|OR_", "silent", "")]
D = collections.OrderedDict()
for r in csv.DictReader(open(sys.argv[1]), delimiter="\t", quoting=csv.QUOTE_NONE): D.setdefault(r["id"], []).append(r)
o = open(sys.argv[2], "w"); o.write("id\tname\tcoder\tseconds\tstretches with sound\tbest line (side, Hz, stretches)\tfinal word\trate\n"); n = collections.Counter()
for i, R in D.items():
    a = R[0]; nm = a["name"]; b = [r for r in R if r["verdict"] == "RATE"]; b = max(b, key=lambda r: float(r["geometric mean"])) if b else None; line = f"{b['side']} {b['rate']} ({b['stretches with line']}/{b['stretches']})" if b else ("many lines" if any(r["verdict"] == "MANY LINES" for r in R) else ""); w = ("", "")
    for p, q, s in W:
        if re.search(p, nm): w = (q, s); break
    if a["verdict"] == "SILENT": w = ("silent", "")
    elif re.search("⊕|^RATE.webm", nm): w = ("samples replayed at many speeds; no single rate", "")
    elif not w[0]:
        d = float(a["seconds"])
        if not line: w = ("none", "")
        elif b and 7045 <= float(b["rate"]) <= 7075 and d < 10: w = ("none; hump of the voice recording near 7,060", "")
        elif b and a["codec"] == "opus": w = ("none; coder", "")
        elif d < 25: w = ("short; line not judged" if b else "short; many lines, not judged", "")
        else: w = ("community copy or third-party upload; lines not judged", "")
    n[w[0].split(";")[0].split(",")[0]] += 1; o.write("\t".join((i, nm, a["codec"], a["seconds"], str(max(int(r["stretches"]) for r in R)), line, *w))+"\n")
print(len(D), dict(n))
