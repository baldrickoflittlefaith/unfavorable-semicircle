"""Test 4b of CHECKS.txt: quarters of a sound laid by themselves on another.   PY -B limit19b.py > limit19b.txt"""
import os; src = open(os.path.dirname(os.path.abspath(__file__)) + "/limit19.py", encoding="utf8").read(); exec(compile(src[:src.index('print("A. DOES')], "limit19", "exec"))
FE = {n: feat(dec(F, *T[n][:2])[:, T[n][2]]) for n in ("5", "23", "16r1", "16r2", "16r3", "17")}
for short, long, back in (("23", "5", 0), ("16r3", "16r2", 0), ("16r3", "16r2", 1), ("16r3", "16r1", 0), ("16r3", "17", 0)):
    A, B = FE[short], FE[long]; q = A.shape[1] // 4; r = []
    for k in range(4):
        p = A[:, k * q:(k + 1) * q]; o = lay(p[:, ::-1] if back else p, B, int(.95 * q)); s = max(o, key=o.get); r.append((T[short][0] - T[long][0] + (k * q - s) * H / R, o[s], max(v for u, v in o.items() if abs(u - s) > 10)))
    d = np.array([v[0] for v in r]); same = max((np.abs(d - v) <= .04).sum() for v in d); print("%s on %s%s: %s | same shift: %d of 4" % (short, long, ", backwards" if back else "", "; ".join("%.3f s (%.2f, next %.2f)" % v for v in r), same))
