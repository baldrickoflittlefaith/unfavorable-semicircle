"""join_wave.py LETTERS.npz KEY.npy KINDS.npz BYTES.npz KERNEL.npy|ours : tests 1 to 3 of CHECKS-source.txt. Does the wave at the end of one noise run on into the start of another?
LETTERS.npz (averages) and BYTES.npz (place of the 5,000 values a second) are written by analysis/holdout-file/letters.py and bytes_all.py. 'ours' = the planted row of analysis/holdout-file/control.py."""
import sys, numpy as np
d = np.load(sys.argv[1]); key = np.load(sys.argv[2], allow_pickle=True).item(); lab = np.load(sys.argv[3])["lab"]; place = np.load(sys.argv[4])["place"]; OURS = sys.argv[5] == "ours"
A = d["avg"].astype(float); pad = int(d["pad"]); pos = d["pos"]; cnt = d["n"]; ST = 8.82; S = .957; W = 200; n = len(A); lab = lab[:len(pos)]
G = [g for g in range(n) if cnt[g] >= (5 if OURS else 1) and g < len(place)]; nm = {g: ("%d" % g if OURS else key[g]) for g in G}; I = {v: k for k, v in nm.items()}
D = np.diff(pos); ok = np.isfinite(D); a, c, D = lab[:-1][ok], lab[1:][ok], D[ok]; X = np.zeros((len(D)+1, 2*n)); r = np.arange(len(D)); X[r, a] = 1; X[r, n+c] += 1; X[r, n+a] -= 1; X[-1, n:] = 1
s = np.linalg.lstsq(X, np.r_[D, 0], rcond=None)[0]; L, of = np.round(s[:n]).astype(int), s[n:]
# first sample of each noise in its average: a common constant, set where the scatter between copies falls
def first(const): return {g: int(round(pad-of[g]+const)) for g in G}
B0 = first(float(sys.argv[6]) if len(sys.argv) > 6 else 2.32); grid = {g: pad+place[g]*ST/24-B0[g] for g in G}  # place of a value, counted from the first sample
if OURS:
    H = 12; KT = np.arange(-H*64, H*64+1)/64; f = (np.arange(400)+.5)/400*.475; K = 2*.475*np.cos(2*np.pi*np.outer(KT, f)).mean(1)*np.cos(np.pi*KT/2/H)**2
else:
    K = np.load(sys.argv[5]); H = (len(K)-1)//16; KT = (np.arange(len(K))-H*8)/8
def ker(t): return np.interp(t, KT, K, left=0, right=0)
wrap = lambda x, p: (x+p/2) % p-p/2
def fit(x, y, gx, gap, it=250):
    """x: last W samples of X, y: first W of Y, gx: place of a value counted from the join, gap: distance of Y's first sample from the join"""
    u = np.r_[np.arange(-W, 0), np.arange(W)+gap]; z = np.r_[x, y]; m = np.r_[np.arange(-W, 0) < -1, np.arange(W) > 0]
    k = np.arange(np.floor((-W-gx)/ST)-H, np.ceil((W+gap-gx)/ST)+H+1); M = ker((u[:, None]-gx-k[None]*ST)/ST); Mm = M*m[:, None]; Lp = 1/np.linalg.norm(Mm, 2)**2; v = w0 = np.zeros(len(k)); t = 1.
    top, bot = z > .88, z < -.88
    def err(raw): e = z-np.clip(raw, -S, S); e[(raw > S*.97) & top] = 0; e[(raw < -S*.97) & bot] = 0; return e
    q = v.copy()
    for _ in range(it): w = np.clip(q+1.5*Lp*(Mm.T@(err(M@q)*m)), -S, S); t2 = (1+np.sqrt(1+4*t*t))/2; q = w+(t-1)/t2*(w-v); v, t = w, t2
    e = err(M@v); near = np.r_[(np.arange(-W, 0) >= -13) & (np.arange(-W, 0) < -1), (np.arange(W) > 0) & (np.arange(W) <= 12)]; return 1e3*np.sqrt(np.mean(e[near]**2)), 1e3*np.sqrt(np.mean(e[m & ~near]**2))
def pair(X, Y, gap=None):
    gx = grid[X]-L[X]; gap = wrap(gx-grid[Y], ST) if gap is None else gap
    return gap, *fit(A[X][B0[X]+L[X]-W:B0[X]+L[X]], A[Y][B0[Y]:B0[Y]+W], gx, gap)
if __name__ == "__main__":
    R = np.full((n, n, 2), np.nan)
    for x in G:
        for y in G: g, m, _ = pair(x, y); R[x, y] = g, m
    M = R[..., 1]; true = [(g, g+1) for g in G if g+1 in G] if OURS else [(I[p[0]], I[p[1]]) for p in "de ef fg gh hi mn no op rs st".split()]
    def rank(x, y): o = [g for g in G if g != x]; return 1+sum(M[x, g] < M[x, y] for g in o), len(o)
    print("TEST 1. miss at the join in 1/1000 of full height; rank among all others; median and lowest of the others; Y moved by (samples)")
    for x, y in true: o = [M[x, g] for g in G if g not in (x, y)]; print("  %s -> %s  miss %6.1f  rank %d of %d   others: median %.0f, lowest %.1f   moved %+.2f" % (nm[x], nm[y], M[x, y], *rank(x, y), np.median(o), min(o), R[x, y, 0]))
    print("  first: %d of %d.  Reverse order (Y before X) first: %d of %d" % (sum(rank(x, y)[0] == 1 for x, y in true), len(true), sum(rank(y, x)[0] == 1 for x, y in true), len(true)))
    def luck(T, word):
        T = [t for t in T if t[0] != t[1]]; v = np.mean([rank(x, y)[0] for x, y in T]); g = np.random.default_rng(7); al = {x: [rank(x, q)[0] for q in G if q != x] for x, _ in T}; h = np.sort([np.mean([g.choice(al[x]) for x, _ in T]) for _ in range(10000)])
        print("  %s: %d pairs, first %d, mean rank %.1f; 10,000 random successors: middle %.1f, lowest 0.1 %% %.1f, lowest %.1f" % (word, len(T), sum(rank(x, y)[0] == 1 for x, y in T), v, np.median(h), h[10], h[0]))
    print("TEST 1b."); luck(true, "the pairs above"); luck([(y, x) for x, y in true], "in reverse")
    if not OURS:
        more = [(I[p[0]], I[p[1]]) for p in "ab bc cd kl lm pq qr tu uv vw yz zA AB HI ST VW".split()]
        for x, y in more: print("  %s -> %s  miss %6.1f  rank %d of %d   moved %+.2f" % (nm[x], nm[y], M[x, y], *rank(x, y), R[x, y, 0]))
        luck(more, "the 16 further pairs"); luck([(y, x) for x, y in more], "in reverse"); luck(true+more, "all 26"); luck([(y, x) for x, y in true+more], "in reverse")
    lim = max(M[x, y] for x, y in true); print("  highest miss of the pairs above: %.1f; share of all other pairs at or below it: %d of %d" % (lim, sum(M[x, y] <= lim for x in G for y in G if x != y and (x, y) not in true), len(G)*(len(G)-1)-len(true)))
    if not OURS:
        print("TEST 2. pairs whose clock is off: distance known from the clock; the five lowest misses among distances -30 to +30 (distance: miss)")
        for p in "ab bc cd kl lm pq qr tu uv vw yz".split():
            x, y = I[p[0]], I[p[1]]; g0 = wrap(grid[x]-L[x]-grid[y], 2*ST); q = {s: pair(x, y, s)[1] for s in range(-30, 31)}; o = sorted(q, key=q.get)[:5]; print("  %s  clock %+.2f (or 17.64 more or less)   %s" % (p, g0, "  ".join("%+d: %.1f" % (s, q[s]) for s in o)))
        print("TEST 3. all pairs with the clock within 0.3 sample and a miss not above %.1f" % lim)
        for x in G:
            for y in G:
                if x != y and abs(wrap(grid[x]-L[x]-grid[y], 2*ST)) < .3 or (x != y and abs(R[x, y, 0]) < .3): 
                    if M[x, y] <= lim: print("  %r -> %r  miss %.1f  moved %+.2f" % (nm[x], nm[y], M[x, y], R[x, y, 0]))
