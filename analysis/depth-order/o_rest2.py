"""R6, fourth part.  PYTHON -B o_rest2.py > o_rest2.txt"""
from o_lib import *; import re
z = np.load(os.environ["SIDES"]); L, Rr = [z[s].astype(float)/32768 for s in "LR"]; hit = [int(a) for a, b in re.findall(r"\((\d+), ([\d.]+)\)", next(l for l in open(H/"o_rest.txt") if l.startswith("pieces with")))]; o = []; ctl = []; m = int(.35*R)
def coh(a, b):
    v = []; w = []
    for u in range(100, 2000, 100): x, y = bp(np.stack([a, b]), u, u+100, 10)[:, 500:-500]; v.append(abs(like(x, y))); w.append(y@y)
    return float(np.average(v, weights=w))
for i in hit:
    k = SEQ[i]; l, r = bp(np.stack([L[k], Rr[k]]), 60, 4000); d = r-(l@r)/(l@l)*l; B = bp(np.stack([l, d]), 250, 3000)**2; e = [db(np.convolve(x, np.ones(m)/m, "valid")[1024:-1024]+1e-14) for x in B]; q = np.where(e[0]-np.median(e[0]) < 3, e[1], -999); p = 1024+int(q.argmax()); s = slice(p, p+m); o.append(coh(l[s], d[s])); j = SEQ[hit[(hit.index(i)+5)%len(hit)]]; ctl.append(coh(L[j][s], d[s]))
print("likeness of the rest with the left side, by bands, in the parts:", np.round(o, 2).tolist(), "middle %.2f"%np.median(o), "| with the left side of another piece: middle %.2f, highest %.2f"%(np.median(ctl), max(ctl)))
