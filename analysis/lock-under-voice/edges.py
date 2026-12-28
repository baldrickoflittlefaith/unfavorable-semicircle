"""edges.py HEARTHSTONE.exe : the exact edges of the break from the program on the left, and the length of the four clips; then the loop beneath against the blocks of LOCK's right side."""
from common import *; import json, sys
P = json.load(open(W+"place.json"))["letters"]; L = dec(LOCK, 2, 0, 120); R = 6000; l = bp(L[:, 0], 100, 740)[::8]
b = np.frombuffer(open(sys.argv[1], "rb").read(), "u1")[::-1].astype(float)[390000:600000]-128; n = len(b)*4; y = np.interp((np.arange(n)*8+4)/32-.5, np.arange(len(b)), b); y = bp(y, 100, 740, R); K = {}
for nm, a, c in (("before", 8, 25), ("after", 36, 56)):
    q = ncc(l[a*R:c*R], y); m = int(q.argmax()); f = .5*(q[m-1]-q[m+1])/(q[m-1]-2*q[m]+q[m+1]); K[nm] = m-a*R+f; g = (l[a*R:c*R]@y[m:m+(c-a)*R])/(y[m:m+(c-a)*R]@y[m:m+(c-a)*R]); K[nm+"g"] = g; print(nm, "the break: likeness to the program", round(float(q[m]), 3), "| start of LOCK at byte", round(390000+K[nm]/4, 2), "from the end")
jump = (K["after"]-K["before"])/R; print("jump of the program across the break:", round(jump, 4), "s")
def fit(nm, t0, t1, w=120):
    o = []
    for i in range(int(t0*R), int(t1*R), 30): k = np.arange(i, i+w); p = np.interp(k+K[nm], np.arange(n), y); o.append((i/R, cor(l[k], p), rms(l[k]-K[nm+"g"]*p)/rms(l[36*R:56*R])))
    return np.array(o)
A = fit("before", 25.9, 26.5); B = fit("after", 33.6, 34.2)
print("left, windows of 20 ms every 5 ms, likeness to the program. Before:", [(round(a, 3), round(c, 2)) for a, c, _ in A[50:76]]); print("After:", [(round(a, 3), round(c, 2)) for a, c, _ in B[36:72]])
s = A[A[:, 1] < .7][0, 0]+.01; e = B[B[:, 1] < .7][-1, 0]+.01; print("break on the left from", round(s, 3), "to", round(e, 3), "s, length", round(e-s, 3), "| length + jump =", round(e-s+jump, 3))
C = clips(); T = 0
for c in "LOCK":
    v = dec(C[c], 1); r = np.array([rms(v[k:k+48]) for k in range(0, len(v)-48, 48)]); z = np.flatnonzero(r > 1e-5); i0, i1 = z[0]*48, (z[-1]+1)*48; T += (i1-i0)/SR; print("clip", c, "holds sound for", round((i1-i0)/SR, 3), "s, file", round(len(v)/SR, 3), "s")
S = [CUT[c][0]+P[c]["lag"]/SR for c in "LOCK"]; print("four clips together", round(T, 3), "s; from the cuts in the reading", round(sum(CUT[c][1]-CUT[c][0] for c in "LOCK"), 3), "| first clip starts", round(S[0], 3), "last would end", round(CUT["K"][1]+P["K"]["lag"]/SR, 3))
m = np.load(W+"loop.npy"); m = np.r_[m, m]; r = bp(dec(LOCK, 1, r=SR) if False else dec(LOCK, 2, r=SR)[:, 1], 15, 320)[::8]; H = []
for rev in (0, 1):
    for off in range(0, 4439, 370):
        pc = m[off:off+1477]; pc = pc[::-1] if rev else pc
        for a in range(0, len(r)-1477, 1 << 20): q = np.abs(ncc(pc, r[a:a+(1 << 20)+1476])); t = np.arange(len(q))+a; q[(t > 25.9*R) & (t < 34.1*R)] = 0; H.append((float(q.max()), rev, off, round((a+int(q.argmax()))/R, 2)))
for rev in (0, 1): print("loop pieces of 0.246 s against LOCK's right side,", "backwards" if rev else "forwards", [(round(a, 2), o, t) for a, v, o, t in sorted(H, reverse=True) if v == rev][:4])
