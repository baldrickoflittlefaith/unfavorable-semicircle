"""TEST C, second step. PY peaks.py FEATURES > peaks.txt: at how many separate block lengths does a soundtrack that met a mark fit the undone text order, and how does the same sound do after we have put it into text order?"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from order import *
def peaks(o):
    o = sorted(o, reverse=True); top = o[0]; K = []
    for x in o:
        if x[0] < top[0] / 2: break
        if all(abs(x[1] / k - 1) > .005 for k in K): K.append(x[1])
    return top, K
for n, lo, hi in (("series~dual-0", 1, 15), ("series~slim-0", 1, 15), ("one-offs~form-2", 1, 15)):
    B = np.load(sys.argv[1] + "/" + n + ".npz")["B0"]; top, K = peaks(scan(B, lo, hi))
    print(f"{n} L\tas posted: tail {top[0]:.1f} at {top[1]:.3f} s from {top[2]}; separate lengths with half of it: {len(K)}: {' '.join('%.3f' % k for k in sorted(K)[:20])}", flush=True)
    t2, K2 = peaks(scan(plant(B, top[1], top[2]), lo, hi)); print(f"\tput into text order by us at {top[1]:.3f} s: tail {t2[0]:.1f} at {t2[1]:.3f} s; separate lengths: {len(K2)}: {' '.join('%.3f' % k for k in sorted(K2)[:20])}", flush=True)
