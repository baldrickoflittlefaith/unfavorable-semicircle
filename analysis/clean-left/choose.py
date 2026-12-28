"""choose.py bestfit1252.txt : (1) whole numbers for the places the table does not explain, chosen together; (2) the rates of all six stretches, from the made wave. Run: PYTHON -B choose.py bestfit1252.txt"""
import sys; from lib import *; import solve as S, read2 as R2, itertools; from odd import *
pr = R2.predict("cp437", sys.argv[1]); v = bytes_(pr)
for a in [(1, "webm", 667., 998.5, .7670, 338246.985), (1, "webm", 168., 339., .8233, 173459.992), (1, "webm", 42., 85., .2438, 43309.472), (0, "webm", 724.6, 1056., .7841, 338246.985), (2, "webm", 719.9, 1051.3, .7520, 338246.985), (0, "mp4", 724.6, 1056., .7841, 338246.985)]:
    u, y, _ = S.loop(*a); p = min((free(u, y, v, ODD, p)[3], p) for p in np.arange(-.02, .0201, .005))[1]; w, g, h, e, r, m = free(u, y, v, ODD, p); A = S.matrix(u, p, K); use = (y >= .8); q = v.copy(); q[ODD] = 0; b0 = (y-h)/g-A@q; B = A[use][:, ODD]; b0 = b0[use]; G = B.T@B; L = np.linalg.cholesky(G)
    # places 27-46 and 694-700 do not touch: two separate searches
    out = []
    for part in (range(0, 10), range(10, 13)):
        part = list(part); Gp = G[np.ix_(part, part)]; best = [(0., [])]
        Lp = np.linalg.cholesky(Gp).T; t = Lp@w[part]                         # |L'(n-w)|^2, taken from the last place back; 4000 best kept
        cand = [(0., ())]
        for i in reversed(range(len(part))):
            new = []
            for c, tail in cand:
                for n in range(int(round(w[part[i]]))-3, int(round(w[part[i]]))+4): s = (n, *tail); new.append((c+(sum(Lp[i, i+j]*s[j] for j in range(len(s)))-t[i])**2, s))
            cand = sorted(new)[:4000]
        out.append(cand[:3])
    print("CLEAN %d %-4s %3.0f s: " % a[:3]+" | ".join("  then ".join("%s +%.1f" % (" ".join(map(str, s)), c) for c, s in o) for o in out), flush=True)
b = np.loadtxt("bytes.txt"); seq = np.r_[b[:701], np.tile(b, 42), b[701:]]; print("whole text of a stretch: %d values" % len(seq))
for n, kind, a0, b0, r0 in ((1, "webm", .5, 1.6, 50000), (1, "webm", 2.4, 5.6, 12500), (1, "webm", 10.3, 21.5, 3125), (1, "webm", 42., 85., 781), (1, "webm", 168., 339., 195), (1, "webm", 667., 998.5, 100), (2, "webm", .5, 1.6, 50000)):
    x = left(video(n, kind), a0, b0); n0 = 1 << int(np.ceil(np.log2(len(x)*1.1))); best = []
    X = np.fft.rfft(x-0, n0); f = np.fft.rfftfreq(n0, 1/FS)
    def like(r):
        """Likeness of the made wave at r values a second with the real one, best start."""
        M = len(seq); k = 1 << int(np.ceil(np.log2(M*2))); Z = np.fft.rfft(np.r_[seq-128, np.zeros(k-M)]); g = f/r*k; ok = g < min(.477*k, len(Z)-2); T = np.zeros(len(f), complex); i = g[ok].astype(int); d = g[ok]-i
        # centre the piece so that its phases turn slowly, then read between lines
        ph = np.exp(2j*np.pi*np.arange(len(Z))*(M/2)/k); Zc = Z*ph; T[ok] = Zc[i]*(1-d)+Zc[i+1]*d; T[f > 19500] = 0; Y = X.copy(); Y[f > 19500] = 0
        tt = np.fft.irfft(T, n0); lo = np.fft.irfft(Y, n0); c = np.fft.irfft(Y*np.conj(T), n0); return c.max()/np.sqrt((tt@tt)*(lo@lo))
    c = [(like(r0*(1+z)), z) for z in np.r_[np.arange(-.01, .0101, .0005), np.arange(-.0004, .00041, .00005)]]; best = max(c); far = max(l for l, z in c if abs(z) > .002)
    print("CLEAN %d %5.1f s: best rate %.2f a second, likeness %.4f (wave without cutting off at the floor); at %d: %.4f; best over 0.2%% away %.3f" % (n, a0, r0*(1+best[1]), best[0], r0, like(r0), far), flush=True)
