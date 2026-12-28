"""join.py VDIR: do SLIM 0 and SLIM 1 share a passage? Three states of the numbers (which.py), pieces of 2,000 numbers of one against the whole other. Mark (CHECKS.txt, part 1): over 0.9."""
import sys, numpy as np; from which import states, like
a, b = states("SLIM 0"), states("SLIM 1")
for t, p, q in (("SLIM 0 in SLIM 1", a, b), ("SLIM 1 in SLIM 0", b, a), ("SLIM 0 in itself, elsewhere", a, a)):
    r = []; l = []
    for k in range(0, len(p)-2000, 1000):
        c = like(p[k:k+2000], q-q.mean()); d = like(p[k:k+2000][::-1], q-q.mean()); 
        if t.endswith("elsewhere"): c[max(0, k-2000):k+2000] = 0
        r.append(c.max()); l.append(d.max())
    print(t, "highest %.3f (piece at %d), last piece %.3f, first piece %.3f; backwards %.3f" % (max(r), int(np.argmax(r))*1000, r[-1], r[0], max(l)))
