"""known.py RATES.jsonl : how many of the known cases does the detector find, and how often does it call a voice clip a rate."""
import sys, json, re; from judge import judge, families
R = [json.loads(l) for l in open(sys.argv[1])]
K = [("LOCUS and ROOT", r"LOCUS \d|ROOT", None, 360), ("BRINE", r"BRINE \d|BRINE0|^(347862|254167|953125|537539|544105|629096|160096|113450|673624|260265)-", None, 5000), ("BRILL 49999, long", "BRILL 49999-D9", "R", 2400), ("CLEAN", "CLEAN \\d", "R", 300), ("CULLET", "CULLET", None, 300), ("FEND 10, 12", "FEND 1", None, 100), ("FOND, right", "FOND", "R", 100), ("MAX TEND", "MAX_TEND", None, 100), ("QUOT", "QUOT", None, 100), ("LOCK, left", "LOCK-P5", "L", 5000), ("LOCK, right", "LOCK-P5", "R", 650), ("HULL", "HULL", "L", 1829.76), ("BROAD", "BROAD", None, 4419.2), ("HOLDOUT", "HOLDOUT|RESET", None, 5000), ("HARVEST", "HARVEST-", None, 5000), ("SLIM 0 and 1, right", "SLIM", "R", 285), ("season 15, fire", "917263|841840", None, 5000)]
tot = [0, 0, 0]; near = lambda f, q, t: abs(f-q) <= t
print("case | sounds | line at R, R/2 or 2R among the 40 strongest | named by the verdict (R times 1/4, 1/3, 1/2, 1 or 2)")
for n, p, s, q in K:
    X = [r for r in R if re.search(p, r["name"]) and r["sides"]]; a = b = 0
    for r in X:
        A = B = False
        for k, v in r["sides"].items():
            if s and k != s: continue
            t = max(.12, 1.6*v["bin"]); A |= any(x[3] >= 12 and any(near(x[0], q*m, t) for m in (.5, 1, 2)) for c in ("d2", "t2", "w4") for x in v[c]); J = judge(v, families(r["codec"], r["sr"]))[0]; B |= bool(J and any(near(J[2][0], q*m, t) for m in (.25, 1/3, .5, 1, 2)))
        a += A; b += B
    tot = [tot[0]+len(X), tot[1]+a, tot[2]+b]; print(f"{n} {q} | {len(X)} | {a} | {b}")
print("sum |", *tot, sep=" | ")
V = [r for r in R if r["sides"] and (re.search(r"BRILL \d", r["name"]) and r["dur"] < 6 or "17020" in r["name"])]; f = [(r["name"][:24], j[2][0], j[2][2]) for r in V for v in r["sides"].values() for j in [judge(v, families(r["codec"], r["sr"]))[0]] if j]; g = [x for x in f if not 7045 <= x[1] <= 7075]; print(f"voice clips under 6 s: {len(V)}; called a rate {len(f)}, of which outside 7,045 to 7,075: {len(g)}", g)
M = [r for r in R if re.search("DELOCK|RETIO|LOVE|REDLOC|CREM|COEF|DIFF|NODE|CFO|alphabet|119472|493569|232825|496113|668315|554401", r["name"]) and r["sides"]]; print("music and long speech:", len(M), "called a rate:", [r["name"][:30] for r in M if any(judge(v, families(r["codec"], r["sr"]))[0] for v in r["sides"].values())])
