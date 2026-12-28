"""jobs.py CLOCK.tsv LIST JOBS.tsv: which clocks go to stage 2. For each side: the three strongest lines with even power (V under 0.3 of K) that aren't within 0.1% of one another, a round rate with even power if there is no such line, and the clocks known from other work."""
import sys, csv, collections
F = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(sys.argv[2])}; g = collections.defaultdict(list); sides = collections.defaultdict(set)
for r in csv.DictReader(open(sys.argv[1]), delimiter="\t", quoting=3):
    sides[r["id"]].add(r["side"])
    if r["K"] and float(r["V"]) < .3*float(r["K"]): g[r["id"], r["side"]].append((float(r["line"]), float(r["K"]), float(r["rate"])))
KNOWN = {"LOCK-P5": {"L": (1500, 5000), "R": (650,)}, "HARVEST-": {"one": (5000,)}, "FEND ": {"one": (100,)}, "FOND 0": {"R": (100,)}, "MAX_TEND": {"one": (100,)}, "QUOT": {"one": (100,)}, "DUAL ": {"both": (16000/3,), "L": (16000/3,), "R": (16000/3,)}, "newing-BROTHER/": {"L": (16000/3,), "R": (16000/3,), "L-R": (16000/3,)}, "JALVINSACH": {"one": (933.5705,)}, "WINGSET": {"one": (5000,)}, "FORM ": {"one": (787.5,)}, "CLEAN ": {"R": (300,)}, "SLIM ": {"R": (285,)}}
J = {}
for (i, s), v in g.items():
    v.sort(key=lambda t: (-t[0], -t[1])); k = []
    for l, K, r in v:
        if all(abs(r/q-1) > .001 for q in k) and len(k) < 3 and (l > 0 or not k): k.append(r)
    for r in k: J[i, s, round(r, 3)] = "found"
for i, f in F.items():
    for k, d in KNOWN.items():
        if k in f[4]:
            for s, R in d.items():
                if s in sides[i]:
                    for r in R:
                        if not any(a == i and b == s and abs(c/r-1) < .001 for a, b, c in J): J[i, s, round(r, 4)] = "known"
J = {k: v for k, v in J.items() if not (("LOCUS" in F[k[0]][4] or "ROOT" in F[k[0]][4]) and abs(k[2]-540) < 1) and k[0] not in ("e7153029", "1ef95626", "59665e9e")}      # 540 = 1.5 x 360, a side line; DUAL 9 has the recording of DUAL 0 and 5, ROOT that of LOCUS 12
with open(sys.argv[3], "w") as o:
    for (i, s, r), w in sorted(J.items(), key=lambda t: float(F[t[0][0]][1])): o.write(f"{i}\t{s}\t{r}\t{min(int(F[i][2]), 2)}\t{F[i][4]}\n")
print(len(J), "jobs;", sum(w == "found" for w in J.values()), "found by stage 1;", len({a for a, _, _ in J}), "soundtracks;", sum(float(F[a][1])*c for a, _, c in J)/1e6, "million values")
