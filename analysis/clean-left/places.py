"""places.py : how many turns of four values does a round have? Averages the 43 rounds, takes the places of the tops, lays them on grids of 250 to 262 turns. Run: PYTHON -B places.py"""
from lib import *
def average(x, s, r, M):
    """Mean of the 43 rounds, M points a round, start s and length r in samples; also each round."""
    i = np.arange(len(x)); R = np.array([np.interp(s+r*(m+np.arange(M)/M), i, x) for m in range(43)]); return R
if __name__ == "__main__":
    for n, kind, a, b, s, r in [(1, "webm", 667., 998.5, .7670*FS, 338246.985), (1, "webm", 168., 339., .8233*FS, 173459.992), (1, "webm", 42., 85., .2438*FS, 43309.472), (2, "webm", 719.9, 1051.3, .7520*FS, 338246.985)]:
        x = left(video(n, kind), a, b); M = 1024*32; R = average(x, s, r, M); A = np.median(R[1:42], 0); B = np.r_[A[-200:], A, A[:200]]
        k = np.array([j for j in range(200, M+200) if B[j] == B[j-48:j+49].max() and B[j] > -100]); pl = []
        for j in k:
            h = 12; p = np.polyfit(np.arange(-h, h+1), B[j-h:j+h+1], 2); pl.append(j-200-p[1]/2/p[0])
        pl = np.array(pl)/M; res = []
        for g in range(1000, 1049, 1):
            u = pl*g; c = np.exp(2j*np.pi*u/4).mean(); d = np.angle(np.exp(2j*np.pi*u/4)*np.conj(c)/abs(c))/2/np.pi*4; d1 = np.angle(np.exp(2j*np.pi*u)*np.conj(np.exp(2j*np.pi*u).mean()))/2/np.pi; res.append((np.sqrt(np.median(d**2)), g, np.sqrt(np.mean(d**2)), np.sqrt(np.median(d1**2))))
        res.sort(); print("CLEAN %d %s %g s: %d tops; best grids (values in a round: middle miss in values, mean-square miss, middle miss from any whole place):" % (n, kind, a, len(pl)), "; ".join("%d: %.3f %.3f %.3f" % (g, q, w, z) for q, g, w, z in res[:5]), "| 1028: ", next("%.3f %.3f" % (q, w) for q, g, w, z in res if g == 1028), flush=True)
