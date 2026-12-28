"""placed.py REST.tsv RESTBACK.tsv [Q] : test B2: which fitted windows count as placed (marks: CHECKS.txt), and the stretches they form."""
import sys, numpy as np
RR = 4419.1909; NF = {l.split("\t")[0]: 0 for l in []}
def read(p): return [(float(a), f, float(o), float(e), float(g), float(h), float(c)) for a, f, o, e, g, h, c in (l.rstrip("\n").split("\t") for l in open(p))]
def placed(L, Q):
    d = {}; out = []
    for r in L:
        if r[3] >= Q and .3 < r[4] < 1.6: d[round(r[0]*4)] = r
    for k, r in d.items():
        nb = [j for j in (-3, -2, -1, 1, 2, 3) if k+j in d and d[k+j][1] == r[1] and abs((d[k+j][2]-d[k+j][0]*RR)-(r[2]-r[0]*RR)) <= 1.1]
        if len(nb) >= 2 and any(abs(j) >= 2 for j in nb): out.append(r)
    return sorted(out)
if __name__ == "__main__":
    A = read(sys.argv[1]); B = read(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != "-" else None
    for Q in (.5, .6, .7, .8, .85, .9, .95): print("explained at least %.2f: forward %4d windows on lines of %d%s" % (Q, len(placed(A, Q)), len(A), "" if B is None else ", reversed %d of %d" % (len(placed(B, Q)), len(B))))
    Q = float(sys.argv[3]) if len(sys.argv) > 3 else .8; P = placed(A, Q); s = [r[6] for r in P]; cov = np.zeros(13200, bool)
    for r in P: k = int(r[0]*4); cov[k:k+2] = True
    print("at %.2f: %d windows, %.2f s of sound; share at the limits there: median %.2f; in all windows without a file %.2f" % (Q, len(P), cov.sum()/4, np.median(s) if s else 0, np.median([r[6] for r in A]))); run = []
    for r in P:
        key = r[2]-r[0]*RR
        if run and run[-1][2] == r[1] and abs(run[-1][3]-key) <= 1.6 and r[0]-run[-1][1] <= 1.3: run[-1][1] = r[0]+.5; run[-1][4].append(r[3]); run[-1][5].append(r[6])
        else: run.append([r[0], r[0]+.5, r[1], key, [r[3]], [r[6]]])
    for a, b, f, k, e, c in run: print("%8.2f to %8.2f s  %-32s value %8d  explained %.2f  at the limits %.2f" % (a, b, f, k+a*RR, np.median(e), np.median(c)))
