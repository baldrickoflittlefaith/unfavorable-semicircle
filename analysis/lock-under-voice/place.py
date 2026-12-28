"""place.py : lays the four letters on LOCK, prints their places, the clips' joins and the pauses of the rule in CHECKS.txt."""
from common import *; import json
L = dec(LOCK, 2, 0, 60); x = dec(READ, 1); P = {}
segs = {s["letter"]: s for s in json.load(open("viewer/review/segments.json"))}
Lb = bp(L, 100, 1600); xb = bp(x, 100, 1600); L7 = bp(L, 700, 1600); x7 = bp(x, 700, 1600); out = {}
for c in "LOCK":
    a, b = int(segs[c]["start"]*SR), int((segs[c]["start"]+segs[c]["length"])*SR); r = []
    for s in (0, 1):
        q = ncc(xb[a:b], Lb[25*SR:35*SR, s]); k = int(q.argmax()); r.append((k+25*SR, q[k]))
    lag = r[1][0]-a; g = [float(x7[a:b]@L7[a+lag:b+lag, s]/(x7[a:b]@x7[a:b])) for s in (0, 1)]
    out[c] = dict(lag=lag, a=a, b=b, g=g); print(c, "in LOCK", [(round(k/SR, 4), round(q, 3)) for k, q in r], "| gain left, right dB", np.round(db(np.abs(g)), 1), "| its clip would run", round(CUT[c][0]+lag/SR, 3), "to", round(CUT[c][1]+lag/SR, 3))
pk = {}; Q = []
for c in "LOCK":
    o = out[c]; i0, i1 = int(CUT[c][0]*SR), int(CUT[c][1]*SR); Q += [(c, p+o["lag"], q+o["lag"]) for p, q in pauses(x, i0, i1)]
print("pauses of each clip, in LOCK's time:", [(c, round(p/SR, 2), round(q/SR, 2)) for c, p, q in Q]); json.dump(dict(letters=out, pauses=Q), open(W+"place.json", "w"))
print("reading: loudest step of each clip, median pause step, dB:", {c: (round(max(db(rms(x[k:k+960])) for k in range(int(CUT[c][0]*SR), int(CUT[c][1]*SR)-960, 960)), 1), round(float(np.median([db(rms(x[p:q])) for p, q in pauses(x, int(CUT[c][0]*SR), int(CUT[c][1]*SR))])), 1)) for c in "LOCK"})
