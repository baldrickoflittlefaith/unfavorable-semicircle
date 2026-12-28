"""The strongest rates at which clicks and steps return.   PY beats.py PCM NAME CHANNELS SIDE START [START ...] LENGTH > ..."""
from common import *
def power(t, f):
    out = np.zeros(len(f))
    for a in range(0, len(f), 4000): out[a:a + 4000] = np.abs(np.exp(2j * np.pi * np.outer(f[a:a + 4000], t)).sum(1)) ** 2 / len(t)
    return out
def best(t, T, n=6, lo=.2, hi=20.):
    f = np.arange(lo, hi, .25 / T); p = power(t, f); o = []
    for j in np.argsort(-p):
        if all(abs(f[j] - f[i]) > 3 / T for i in o): o.append(j)
        if len(o) == n: break
    return [(f[j], p[j]) for j in o]
if __name__ == "__main__":
    n, ch, side = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); x = sound(n, ch, side); *S, T = map(float, sys.argv[5:])
    for s in S:
        for kind in ("click", "level"):
            t = events(x[int(s * R):int((s + T) * R)], kind, .03); print(f"{n} {'LR'[side]} {s:.0f} to {s + T:.0f} s, {kind}, {len(t)} events (chance about {np.log(20 * T * 4):.0f}): " + "; ".join(f"{1 / f:.5f} s ({p:.0f})" for f, p in best(t, T)), flush=True)
