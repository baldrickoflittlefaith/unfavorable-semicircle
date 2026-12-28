"""words.py : the text before the list in CLEAN 2 (4:45) and the short sound of CLEAN 0 (5:58), at 200 values a second. Run: PYTHON -B words.py"""
from lib import *
import solve as S
from short_read import solve as openread, show
RATE = 200
def loopread(rounds, n, p, K, hold={}):
    """rounds: heights + 128, one row a round, 8 places a value. Closed loop of n values; hold = known values."""
    y = np.median(rounds, 0); M = len(y); u = (np.arange(M)+.5)/8; A = S.matrix(u, p, K, n); g, h = 1.0058, -.8; y = (y-h)/g; q = np.zeros(n); F = np.ones(n, bool)
    for i, t in hold.items(): q[i] = t; F[i] = False
    fl = y < 1.2; use = ~fl; r = y-A@q; B = A[:, F]
    for _ in range(8):
        w = np.linalg.solve(B[use].T@B[use]+1e-5*np.eye(F.sum()), B[use].T@r[use]); m = B@w-r; new = ~fl | (m > .3)
        if (new == use).all(): break
        use = new
    q[F] = w; return q, np.sqrt((np.where(fl, np.maximum(m, 0), m)**2).mean())
if __name__ == "__main__":
    x = left(video(2), 284.49426, 321.1); i = np.arange(len(x)); G = {}
    for nm, first, cnt in (("first group", 1, 23), ("second group", 1+2302/59, 23), ("third group", 1+4604/59, 23)):
        u = (np.arange(59*8)+.5)/8; G[nm] = np.array([np.interp((1+(u+59*(first+m))/RATE)*FS, i, x) for m in range(cnt)])+128
    al = np.concatenate(list(G.values()))
    print("CLEAN 2: spread of the rounds round their middle %.2f step (%d rounds)" % (np.sqrt(((al-np.median(al, 0))**2).mean()), len(al)))
    for K in (28, 29):
        for p in (.10, .14, .18, .22, .26): v, e = loopread(al, 59, p, K); print("  start %.2f, pitches to %d of 29.5: misfit %.2f" % (p, K, e))
    v, e = loopread(al, 59, .18, 28); print(" ".join("%.1f" % t for t in v)); print(show(v))
    for nm, R in G.items(): print("  %-13s" % nm, " ".join("%.1f" % t for t in loopread(R, 59, .18, 28)[0]))
    x = left(video(0), 356.88551, 363.1777)
    r = []
    for p in np.arange(-.5, .5, .04): v, e = openread(x, 1., RATE, 0, 300, p, it=3); r.append((e, p, v))
    r.sort(key=lambda t: t[0]); print("CLEAN 0: misfit by start:", " ".join("%.2f: %.2f" % (p, e) for e, p, v in sorted(r, key=lambda t: t[1])))
    for p in (r[0][1], -.18):
        v, e = openread(x, 1., RATE, 0, 858, p); print("CLEAN 0, start %.2f, misfit %.2f" % (p, e)); print(show(v))
        for j in range(0, 858, 143): print(" ".join("%.0f" % t for t in v[j:j+143]))
