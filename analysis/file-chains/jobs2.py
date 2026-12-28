"""jobs2.py CLOCK.tsv LIST JOBS.tsv JOBS2.tsv: held or joined values also move the power over the step, so the rule of jobs.py (even power) can pass them by. For each side with a CLOCK: its two strongest lines of any kind with K of 0.1 or more, at 100 a second or more, that jobs.py didn't take."""
import sys, csv, collections
F = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(sys.argv[2])}; have = {tuple(l.split("\t")[:3]) for l in open(sys.argv[3])}; g = collections.defaultdict(list); n = 0; snd = set()
for r in csv.DictReader(open(sys.argv[1]), delimiter="\t", quoting=3):
    if r["K"] and float(r["K"]) >= .1 and float(r["rate"]) >= 100 and float(r["line"]) > 0: g[r["id"], r["side"]].append((float(r["line"]), float(r["rate"])))
with open(sys.argv[4], "w") as o:
    for (i, s), v in sorted(g.items(), key=lambda t: float(F[t[0][0]][1])):
        if any(w in F[i][4] for w in ("LOCUS", "ROOT", "BRINE", "CULLET", "DUAL 9")): continue      # their clocks are known
        k = []
        for l, r in sorted(v, reverse=True):
            if len(k) < 2 and all(abs(r/q-1) > .001 for q in k): k.append(r)
        for r in k:
            if not any(a == i and b == s and abs(float(c)/r-1) < .001 for a, b, c in have): n += 1; snd.add(i); o.write(f"{i}\t{s}\t{r}\t{min(int(F[i][2]), 2)}\t{F[i][4]}\n")
print(n, "jobs,", len(snd), "soundtracks")
