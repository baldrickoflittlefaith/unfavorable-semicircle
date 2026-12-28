"""Check 5 and all lags to the end of the list.   pairs.py NAME..."""
import sys, numpy as np; from data import *
for name in sys.argv[1:]:
    P = load(name).mean(1); t = 8 if "slim" in name else 3; n = len(P); q = (L(P[1:] - P[:-1]) < t); e, o = q[::2], q[1::2]; s = np.sqrt(e.var() / len(e) + o.var() / len(o)); z = []
    for b in np.array_split(np.arange(n - 1), 20): u, w = q[b[b % 2 == 0]], q[b[b % 2 == 1]]; z.append(u.mean() - w.mean())
    N = np.array([0] + [(L(P[k:] - P[:-k]) < t).mean() for k in range(1, n - 60)]); y = np.where(np.arange(len(N)) > 150, (N - N[200:].mean()) * np.sqrt(n - np.arange(len(N))), 0); j = np.argsort(-y)[:3]
    print(f"{name:12s} PAIRS even {e.mean():.3f} odd {o.mean():.3f} difference {e.mean()-o.mean():+.3f} ({(e.mean()-o.mean())/s:+.1f} spreads); in 20 stretches {min(z):+.2f} to {max(z):+.2f} | at half the list ({n//2}) {N[n//2]:.3f}; mean {N[200:].mean():.4f}; highest beyond 150:", ", ".join(f"{int(k)}: {N[k]:.3f}" for k in j), flush=True)
