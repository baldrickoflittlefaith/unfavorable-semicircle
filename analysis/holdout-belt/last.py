"""last.py GROUPS.pkl STRANDS.pkl POINTS.tsv CN.pkl : all places of each piece of HOLDOUT in BELT/RATE at 0.85 over 150 bytes or more, with the difference of the entry numbers. Written after step 7."""
import sys, pickle, numpy as np
from overlay import streams, sounds
from compare_numbers import frames
from pieces import PC, places, wrap
L = sounds(*sys.argv[1:3]); P = np.array([float(l.split("\t")[1]) for l in open(sys.argv[3]) if l[0].isdigit()]); S = streams(P); G = pickle.load(open(sys.argv[4], "rb"))[1]
for nm, st, a, b in PC:
    h = S[st][a:b]; q = frames(S[st], .9)[0]; q = q[(q[:, 0] >= a) & (q[:, 0] < b)]; R = []
    for k, (t, o) in L.items():
        for d, N, r in places(h, o): e = [wrap(p[1]-g[1]) for p in q for g in G[k] if g[0]-(p[0]-a) == d]; R.append((k, t, d, N, r, np.median(e) if e else np.nan, len(e)))
    print(nm, "frames in the piece", len(q), "| places", len(R), "| numbers within 15:", sum(abs(x[5]) < 15 for x in R), "| no number to compare:", sum(x[6] == 0 for x in R))
    for x in sorted(R, key=lambda x: abs(x[5]) if x[6] else 999)[:4]: print("    %s %s distance %d, %d bytes at %.2f; numbers differ by %.0f (%d frames)" % x)
