"""odd.py bestfit1252.txt : the places that the table does not explain, all else held; and the wave made from the bytes against the real one, with the right and with wrong tables. Run: PYTHON -B odd.py bestfit1252.txt"""
import sys; from lib import *; import solve as S, read2 as R2
N = 767; ODD = [27, 30, 33, 36, 39, 40, 41, 42, 43, 46, 694, 697, 700]; K = 366
def bytes_(pr):
    v = np.zeros(N)
    for c, k in R2.pairs().items(): v[k] = pr[c]; v[(k+1) % N] = 13; v[(k+2) % N] = 10
    for k in (27, 30, 33, 36, 43, 46, 694, 697): v[k+1] = 13; v[k+2] = 10
    return v
def free(u, y, v, odd, p):
    """y = gain*(wave of bytes)+height; free places, gain and height by least squares; floor places only where the wave rises over them."""
    A = S.matrix(u, p, K); q = v.copy(); q[odd] = 0; X = np.c_[A[:, odd], A@q, np.ones(len(u))]; fl = y < .8; use = ~fl
    for _ in range(8):
        w = np.linalg.lstsq(X[use], y[use], rcond=None)[0]; m = X@w; new = ~fl | (m > y+.3)
        if (new == use).all(): break
        use = new
    d = np.where(fl, np.maximum(m-y, 0), m-y); c = np.where(m < y[fl].mean(), y[fl].mean(), m); return w[:-2]/w[-2], w[-2], w[-1], np.sqrt((d**2).mean()), np.corrcoef(c, y)[0, 1], m
if __name__ == "__main__":
    ST = [(1, "webm", 667., 998.5, .7670, 338246.985), (1, "webm", 168., 339., .8233, 173459.992), (1, "webm", 42., 85., .2438, 43309.472), (0, "webm", 724.6, 1056., .7841, 338246.985), (2, "webm", 719.9, 1051.3, .7520, 338246.985), (0, "mp4", 724.6, 1056., .7841, 338246.985)]
    pr = R2.predict("cp437", sys.argv[1]); v = bytes_(pr); al = []
    print("places", ODD)
    for a in ST:
        u, y, R = S.loop(*a); p = min((free(u, y, v, ODD, p)[3], p) for p in np.arange(-.06, .061, .005))[1]; w, g, h, e, r, m = free(u, y, v, ODD, p); al.append(w); print("CLEAN %d %-4s %3.0f s: start %+.3f, volume %.4f, height %+.2f, miss %.2f step, likeness %.5f: " % (*a[:3], p, g, h, e, r)+" ".join("%.1f" % t for t in w), flush=True)
        if a is ST[0]: keep = (u, y, p)
    al = np.array(al); md = np.median(al, 0); print("middle  "+" ".join("%.2f" % t for t in md)); print("spread  "+" ".join("%.2f" % t for t in np.ptp(al, 0)))
    b = v.copy(); b[ODD] = np.round(md); u, y, p = keep; z = lambda q: free(u, y, q, [], p)[1:5]
    print("all 767 bytes whole, nothing free but volume and height: volume %.4f, height %+.2f, miss %.2f step, likeness %.5f" % z(b))
    T = {"list one line later": {c: pr[max(1, c-1)] for c in pr}, "code page 850": R2.predict("cp850", sys.argv[1]), "code page 852": R2.predict("cp852", sys.argv[1]), "Windows-1252 itself": {c: c for c in pr}}
    for k, t in T.items():
        q = b.copy(); x = bytes_(t)
        for c, j in R2.pairs().items(): q[j] = x[j]
        print("  %-22s miss %.2f, likeness %.5f" % (k, *z(q)[2:]))
    print("  the bytes backwards     miss %.2f, likeness %.5f" % min((z(np.roll(b[::-1], s))[2:] for s in range(0, N, 1)), key=lambda t: t[0]))
    q = b.astype(int); np.savetxt("bytes.txt", np.roll(q, -701)[None], fmt="%d", delimiter=" ", header="The 767 bytes of one play of CLEAN's left pattern, from character 1 on"); print("bytes from character 1 on: bytes.txt")
