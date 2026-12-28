"""rates.py : the different rates of values at which ⊕BROTHER plays the matched samples that have a clock (matches.tsv). One line for each place: the match with the highest likeness. Rates nearer than 0.06 semitone are one."""
import csv, os, collections, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); P = {}
for r in csv.DictReader(open(f"{H}/matches.tsv"), delimiter="\t"):
    if float(r["clock"]):
        k = (r["soundtrack"], round(float(r["time"])/.05)); P[k] = max(P.get(k, (0,)), (float(r["likeness"]), 12*np.log2(44100/float(r["clock"])/float(r["speed"])), r["reference"], float(r["speed"])))
for n in sorted({k[0][:-1] for k in P}):
    v = sorted(x[1] for k, x in P.items() if k[0][:-1] == n); c = []
    for x in v:
        if c and x-c[-1][-1] < .06: c[-1].append(x)
        else: c.append([x])
    m = np.array([np.median(x) for x in c]); d = (m+.125) % .25-.125; print(f"{n}: {len(v)} places with a clock, {len(c)} different rates, {sum(abs(d) < .02)} within 0.02 of a quarter semitone (chance 16%), {sum(abs(d) < .035)} within 0.035 (28%), near 0.113 (sound slowed 10 or 20 times) {sum(abs(d-.113) < .02)+sum(abs(d+.25-.113) < .02)}"); print("   values a second (semitones under 44,100, places):", ", ".join(f"{44100*2**(-a/12):.0f} ({a:.2f}, {len(x)})" for a, x in zip(m, c)))
