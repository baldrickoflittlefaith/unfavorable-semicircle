"""The most that any search could read: the search is started at the TRUE numbers and left to wander among everything that explains the sound as well (temperature 1).
(solve() stops after a tenth of the steps when it starts at the last temperature, hence the 10.) A bit counts as readable if the majority of what it visits agrees with the truth. Too little wandering makes this too hopeful, never too gloomy.
  PY -I -B bound.py WORK NAME FIRST LAST STEPS   (WORK holds solve.so and NAME.npz from mk.py)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
W_, nm, i0, i1, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
S = Solver(W_ + "/solve.so"); d = np.load(f"{W_}/{nm}.npz"); y = d["y"]; A = list(d["A"]) + [len(y)//160]; st = fresh(); by = d["bytes"]; R = []
for i, (a, c) in enumerate(zip(A, A[1:])):
    p = unpack(by[a]); s0 = st.copy(); s = S.decode(p, st)
    if i < i0 or i >= i1 or abs(s).max() < 100: continue
    m, e, ed = held(y, a, c); pr, mm = problem(m, e, ed); et = ((pr[3][0] @ (s/32768) - pr[3][1])**2).sum(); T = bits(p); q = np.zeros(260); 
    for k in range(3):
        out, E, _, _ = S.solve(pr, np.repeat(s0, 64), [0, 0, 0, 10*n*(k+1)], seed=i*10+k+1, m=mm, every=6, hot=1., lar=p[None]); q = q + np.array([bits(o) for o in out]).mean(0)
    ok = (q/3 > .5) == T; R.append((c-a, (abs(s.astype(int)) >= 32760).mean(), et, E.min(), np.median(E), ok.mean(), ok[:36].mean(), ok[36:].mean())); print(i, *[round(float(v), 2) for v in R[-1]], flush=True)
R = np.array(R); print(f"{nm}: frames {len(R)}; bits readable at most, median {np.median(R[:,5]):.3f}; frames with 80% or more {np.mean(R[:,5]>=.8):.2f}; under 30% clipped: {np.mean(R[R[:,1]<.3,5]>=.8):.2f} of {np.sum(R[:,1]<.3)}")
