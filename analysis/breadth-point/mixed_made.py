"""M2: a mixed list made by us from BREADTH's clean part, and the first part without its order, through mixed.py's program.   nice PYTHON -B analysis/breadth-point/mixed_made.py > analysis/breadth-point/mixed_made.txt"""
import numpy as np, sys; sys.path.insert(0, "analysis/breadth-point"); sys.argv = sys.argv[:1] + ["."]; from mixed import *
P, g, c = frames(0); r = np.random.default_rng(1)
F = {'xyz': .261, 'xyy': .07, 'xzz': .062, 'xyx': .048, 'zyz': .047, 'yyx': .047, 'zzx': .046, 'zyy': .045, 'yzz': .041, 'zxx': .04, 'zzy': .04, 'yyz': .036, 'xzx': .036, 'zxz': .032, 'yxx': .031, 'yzy': .031, 'yxy': .028, 'xxz': .023, 'xxy': .022, 'xzy': .007, 'zyx': .005}
M = np.array([["xyz".index(v) for v in k] for k in F]); p = np.array(list(F.values())); w = r.choice(len(M), len(P), p=p / p.sum()); same = np.r_[False, (np.diff(P, axis=0) == 0).all(1)]
for i in np.flatnonzero(same): w[i] = w[i - 1]
X = np.take_along_axis(P - CEN, M[w], 1) + CEN
k = (g - 1) // 16; Y = P.copy(); gg = np.arange(g.max() + 1)
for a in range(1, 48577, 3200): gg[a:min(a + 3200, 48577)] = r.permutation(gg[a:min(a + 3200, 48577)])
o = np.argsort(gg[g], kind="stable"); Yg, Yc, Y = gg[g][o], c[o], P[o]
def four(nm, P, g, c, A):
    n = A.stop - A.start; v = [run(P, g, c, 1, A)[:2], run(P, g, c, 1, A, perm=np.argsort(rng.random((n, 16)), 1))[:2], run(P, g, c, 9, A)[:2], run(P, g, c, 1, slice(A.start * 16 // 17, A.stop * 16 // 17), N=17)[:2]]; print(f"{nm}: hypothesis, shuffled in the band, 8 later, 17 steps: all ends {[round(float(x[0]), 3) for x in v]}; far ends {[round(float(x[1]), 3) for x in v]}", flush=True)
four("the real first part          ", P, g, c, slice(0, 3036)); four("clean part, mixed by us      ", X, g, c, slice(4000, 7000)); four("first part, groups shuffled  ", Y, Yg, Yc, slice(0, 3036))
