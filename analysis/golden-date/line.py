"""line.py : the common machine. map (wave from bytes) -> best (byte 5, byte 6) of an eight-byte field, pooled over records."""
import sys, os, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+"/../golden-again"); sys.dont_write_bytecode = True
A, B = -100, 440; P = np.arange(A, B); X = np.arange(-30, 336, 1/3); PH = np.arange(len(X)) % 3; X0 = np.repeat(np.arange(-30, 336), 3)
import uuid; from place_t import u, KNOWN
FA = {0: 42, 1: 42, 2: 0, 3: 0, 6: 0, 7: 0, 10: 0, 11: 0, 12: 0, 13: 0, 14: 0, 15: 0, 24: 15, 25: 1, 26: 1, 27: 0, 28: 12, 29: 1, 38: 18, 39: 0, 40: 0, 41: 0, -1: 0, -2: 0}
for i, (s, t) in enumerate([(1, 4), (1, 4), (2, 6), (2, 6), (2, 0), (8, 21), (8, 17), (16, 0), (4, 8), (4, 8), (8, 10), (1, 4), (12, 19), (0, 0), (60, 1), (16, 15), (84, 1)]): FA.update({42+4*i: s, 43+4*i: 0, 44+4*i: t, 45+4*i: 0})
FA.update({113: 0, 112: 33, 120: 0, 121: 0}); FS = dict(FA); FA.update({183+i: b for i, b in enumerate(KNOWN)})
GS = np.frombuffer(uuid.UUID("83d6e83b-900b-48a3-9835-57656b6f6474").bytes_le, "u1").astype("f8"); KS = np.r_[u("Microsoft-Windows-SettingSync"), GS, u("Microsoft-Windows-SettingSync/Debug")]
for i, s in ((12, 28), (14, 58), (16, 70)): FS[42+4*i] = s
FS.update({199+i: b for i, b in enumerate(KS)}); FX = (FA, FS); HELD = [np.array([a in F for a in P]) for F in FX]
REG = [((X > 46) & (X < 108)) | ((X > 188) & (X < 336)), ((X > 46) & (X < 108)) | ((X > 204) & (X < 336))]      # places whose near bytes are known
FOLD = X < 238      # fold 1: list and name; fold 2: number and channel
LO, HI = 2., 250.5
HIGH = [(0, p) for p in (243, 245, 246, 252, 253, 254, 257)]+[(1, p) for p in (258, 259, 263, 265)]
LOWC = [(0, p) for p in (201, 217, 247, 249, 250, 251, 256, 273, 301, 311, 98, 106)]+[(1, p) for p in (257, 261, 262, 264, 270)]
class FIR:
    """no filter: free taps -L to L at each of the three places in a byte"""
    def __init__(s, L): s.L = L; s.n = 3*(2*L+1)+1
    def fit(s, D, keep, w):      # keep: places used; D: data
        L = s.L; m = 2*L+1; c = np.zeros(s.n); cs = 0
        out = np.zeros((3, m+1))
        for f in range(3):
            hh = np.zeros((m+1, m+1)); bb = np.zeros(m+1); HH = []
            for it in range(2):
                hh[:] = 0; bb[:] = 0
                for t in (0, 1):
                    I = np.flatnonzero(D.T == t)
                    for x in np.flatnonzero((PH == f) & REG[t] & keep[t]):
                        i0 = X0[x]-A; Q = np.c_[D.V[I][:, i0-L:i0+L+1], np.ones(len(I))]; z = D.Z[I, x]; g = D.ok[I, x]
                        if it: mm = Q@out[f]; g = g & (mm > 1.5) & (mm < 250) & (abs(mm-z) < 6)
                        W = w[I]*g; hh += (Q*W[:, None]).T@Q; bb += (Q*W[:, None]).T@z
                out[f] = np.linalg.solve(hh+np.eye(m+1)*1e-3, bb)
        K = np.zeros((len(X), len(P)))
        for x in range(len(X)): i0 = X0[x]-A; K[x, i0-L:i0+L+1] = out[PH[x], :-1]
        return K, out[PH, -1]
G = np.arange(-560, 560.001, .05)
def tables(NF, odd):
    df = .00025; fine = np.arange(0, NF[-1]+.01, df)+df/2; TRI = [np.interp(fine, NF, np.eye(len(NF))[i], right=0) for i in range(len(NF))]; d = X[:, None]-P[None]; o = []
    for fn, tt in ((np.cos, TRI), (np.sin, TRI[1:] if odd else [])):
        for t in tt:
            nz = np.flatnonzero(t); g = np.zeros(len(G))
            for j in range(0, len(nz), 200): q = nz[j:j+200]; g += fn(np.pi*np.outer(G, fine[q]))@t[q]*df
            o.append(np.interp(d, G, g))
    return np.array(o)
class SPEC:
    """a filter with nodes; vol: gain held up to 0.92; sq: square term"""
    def __init__(s, NF, odd=True, vol=None, sq=False): s.NF = NF; s.B = tables(NF, odd); s.vol = vol; s.sq = sq; s.ne = None
    def prepare(s, D, w):
        Q = np.einsum("bxp,ip->ixb", s.B, D.V, optimize=True); Q = np.concatenate([Q, np.ones(Q.shape[:2]+(1,))]+([((D.Z-128)**2/1e4)[..., None]] if s.sq else []), 2); c = None; N = Q.shape[2]
        for it in range(3):
            HH = np.zeros((len(X), N, N)); BB = np.zeros((len(X), N))
            for x in range(len(X)):
                g = D.ok[:, x] & np.where(D.T == 0, REG[0][x], REG[1][x])
                if c is not None: m = Q[:, x]@c; g = g & (m > 1.5) & (m < 250) & (abs(m-D.Z[:, x]) < 5)
                W = w*g; HH[x] = (Q[:, x]*W[:, None]).T@Q[:, x]; BB[x] = (Q[:, x]*W[:, None]).T@D.Z[:, x]
            s.HH, s.BB = HH, BB; s.T = None; c = s.coef(np.ones(len(X), bool))
        # sums per kind of record are not split: a place left out is left out for both kinds
    def coef(s, keep):
        h = s.HH[keep].sum(0)+np.eye(s.HH.shape[1])*1e-3; b = s.BB[keep].sum(0)
        if s.vol is None: return np.linalg.solve(h, b)
        f = np.zeros(len(h), bool); f[:len(s.NF)] = s.NF <= .9201; c = np.zeros(len(h)); c[f] = s.vol; r = ~f; c[r] = np.linalg.solve(h[np.ix_(r, r)], b[r]-h[np.ix_(r, f)]@c[f]); return c
    def fit(s, D, keep, w):
        if s.ne is None: s.prepare(D, w); s.ne = 1
        c = s.coef(keep[0] & keep[1]); s.c = c; n = len(s.B); s.c2 = c[n+1] if s.sq else 0.; return np.tensordot(c[:n], s.B, 1), np.full(len(X), c[n])
class EDGE:
    """flat gain, edge given by centre and width only (error function)"""
    def __init__(s): s.CW = [(c, w) for c in np.arange(.951, .9601, .0015) for w in np.arange(.006, .0151, .0015)]; s.ne = None
    def prepare(s, D, w):
        from scipy.special import erfc; df = .00025; fine = np.arange(0, 1.05, df)+df/2; d = X[:, None]-P[None]; s.K = []; s.HH = []
        cs = [np.cos(np.pi*np.outer(G[j:j+400], fine)) for j in ()]
        g = np.zeros((len(s.CW), len(G))); R = np.array([.5*erfc((fine-c)/w/2**.5) for c, w in s.CW])*df
        for j in range(0, len(G), 400): g[:, j:j+400] = R@np.cos(np.pi*np.outer(fine, G[j:j+400]))
        reg = np.where(D.T[:, None] == 0, REG[0][None], REG[1][None])
        for q in g:
            K = np.interp(d, G, q); m = D.V@K.T; u = D.ok & reg & (m-1 > 1.5) & (m-1 < 250) & (abs(m-1-D.Z) < 5); W = w[:, None]*u; s.K.append(K)
            s.HH.append(np.array([(W*a).sum(0) for a in (m*m, m, np.ones_like(m), m*D.Z, D.Z, D.Z**2)]))
    def fit(s, D, keep, w):
        if s.ne is None: s.prepare(D, w); s.ne = 1
        best = None; k = keep[0] & keep[1]
        for K, h, cw in zip(s.K, s.HH, s.CW):
            a, b, c, d, e, f = h[:, k].sum(1); q = np.linalg.solve([[a, b], [b, c]], [d, e]); r = (f-q@[d, e])/c
            if best is None or r < best[0]: best = (r, K, q, cw)
        s.c = (*best[3], *best[2]); return best[1]*best[2][0], np.full(len(X), best[2][1])
class Data: pass
def load(OUT, cubic=False, sel=None, gap=0.):
    q = np.load(OUT+"/w.npz"); D = Data(); D.Z = q["Zc" if cubic else "Z"]; D.V = q["V"]; D.T = q["T"]; D.R = q["RUN"]; D.grp = q["grp"]
    if sel is not None: s = sel(D); D.Z, D.V, D.T, D.R, D.grp = D.Z[s], D.V[s], D.T[s], D.R[s], D.grp[s]
    cut = (D.Z <= LO) | (D.Z >= HI); near = cut.copy()
    for j in range(1, int(round(gap*3))+1): near[:, j:] |= cut[:, :-j]; near[:, :-j] |= cut[:, j:]
    D.near = near & ~cut if gap else np.zeros_like(cut); D.ok = (D.Z > 1.5) & (D.Z < 250) & ~D.near; _, g = np.unique(D.grp, return_inverse=True); D.g = g; D.n = g.max()+1; D.w = 1./np.bincount(g)[g]; return D
def resid(K, S, D, keep):      # misfit on known places, record by record
    m = D.V@K.T+S; r = np.where(D.T[:, None] == 0, REG[0][None], REG[1][None]) & keep[None] & D.ok & (m > 1.5) & (m < 250); return np.sqrt(np.where(r, (m-D.Z)**2, 0).sum(1)/np.maximum(r.sum(1), 1))
def solve(K, S, z, near, v, free, test=(), hold={}, lev=False, rounds=6, pull=.003):
    """bytes 'free' (indices) solved within 0 to 255; 'test' without limits or aim. Returns bytes, estimate, weight matrix, misfit"""
    x = v.copy(); 
    for a, b in hold.items(): x[a-A] = b
    lo, hi = free[0]-14, free[-1]+14; xs = np.flatnonzero((X >= P[lo]) & (X <= P[hi])); Kx = K[xs]; zz = z[xs]; nr = near[xs]; F = np.r_[free]; nt = len(test); ist = np.isin(F, test); y0 = zz-S[xs]-Kx@x+Kx[:, F]@x[F]; KF = Kx[:, F]; g = x[F].copy(); wt = np.where(ist, 0, pull**2)
    if lev: KF = np.c_[KF, np.ones(len(xs))]; ist = np.r_[ist, False]; g = np.r_[g, 0.]; wt = np.r_[wt, 1.]
    N = len(g); bnd = ~ist
    if lev: bnd[-1] = False
    s = g.copy(); use = (zz > LO) & (zz < HI) & ~nr; st = np.zeros(N, int)
    for _ in range(rounds):
        Au = KF[use]; h = Au.T@Au+np.diag(wt+1e-9); b = Au.T@y0[use]+wt*g; st[:] = 0
        for _ in range(40):
            f = st == 0; s[st > 0] = 255.; s[st < 0] = 0.; s[f] = np.linalg.solve(h[np.ix_(f, f)], b[f]-h[np.ix_(f, ~f)]@s[~f]); gr = h@s-b
            new = np.where(f, np.where(bnd & (s < 0), -1, np.where(bnd & (s > 255), 1, 0)), np.where((st < 0) & (gr < 0) | (st > 0) & (gr > 0), 0, st))
            if (new == st).all(): break
            st = new
        m = KF@s+(zz-y0); u = (((zz > LO) & (zz < HI)) & ~nr) | ((zz <= LO) & (m > LO+.3)) | ((zz >= HI) & (m < HI-1))
        if (u == use).all(): break
        use = u
    r = np.sqrt((np.where(use, m-zz, 0)**2).sum()/max(use.sum(), 1)); x[F] = s[:len(F)]
    if not nt: return x, None, None, r
    f = (st == 0) & ~ist; t = np.array([list(F).index(a) for a in test]); M = h[np.ix_(t, t)]-h[np.ix_(t, f)]@np.linalg.solve(h[np.ix_(f, f)], h[np.ix_(f, t)]); return x, s[t], M, r
def pool(D, K, S, base, kind, a6, last=1, lev=False, corr=0.):
    """field of eight bytes whose seventh is at a6. last: value of the eighth, held. Returns pooled estimate, per record"""
    o = []; h0 = HELD[kind]
    for i in np.flatnonzero(D.T == kind):
        a = a6-6; j = np.arange(max(a-40, -45), min(a+48, 345))-A; fr = ~h0[j]; fr |= (j+A >= a) & (j+A <= a6); fr &= j+A != a6+1; z = D.Z[i]-corr*(D.Z[i]-128)**2/1e4 if corr else D.Z[i]
        x, e, M, r = solve(K, S, z, D.near[i], base[i], j[fr], (a6-1-A, a6-A), {a6+1: last}, lev); o.append((i, e, M, r))
    I = np.array([q[0] for q in o]); E = np.array([q[1] for q in o]); M = np.array([q[2] for q in o]); w = D.w[I]/np.maximum([q[3] for q in o], .5)**2; return I, E, M, w
def mean(E, M, w): W = M*w[:, None, None]; return np.linalg.solve(W.sum(0), np.einsum("iab,ib->a", W, E))
def boot(D, I, E, M, w, N=200):
    rng = np.random.default_rng(1); g = D.g[I]; o = [mean(E, M, w*np.bincount(rng.integers(0, D.n, D.n), minlength=D.n)[g]) for _ in range(N)]; return np.array(o)
def bases(D, K, S, lev=False, corr=0.):
    o = D.V.copy(); 
    for i in range(len(o)):
        j = np.arange(-45, 345)-A; z = D.Z[i]-corr*(D.Z[i]-128)**2/1e4 if corr else D.Z[i]; o[i] = solve(K, S, z, D.near[i], D.V[i], j[~HELD[D.T[i]][j]], (), {}, lev)[0]
    return o
def away(p): k = ~((X > p-10) & (X < p+5)); return [k, k]      # places within 4 of the eight bytes left out of the fit
