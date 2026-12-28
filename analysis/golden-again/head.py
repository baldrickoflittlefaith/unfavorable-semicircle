"""head.py : a record's head solved with the format's own bytes held fixed and the bytes asked for free (0 to 255, no liking for zeros). Used by the later programs. Run alone: the test on made-up records."""
import sys, os, numpy as np
CUT, W, VOL, SH = .955, 80, .966, 1.25; LO, HI = -.6, 258.
def kernel(d, cut=None): cut = cut or CUT; return np.sinc(cut*d)*cut*np.where(np.abs(d) < W, np.cos(np.pi*d/(2*W))**2, 0)
FIX = {0: 42, 1: 42, 2: 0, 3: 0, 6: 0, 7: 0, 10: 0, 11: 0, 12: 0, 13: 0, 14: 0, 15: 0, 24: 15, 25: 1, 26: 1, 27: 0, 28: 12, 29: 1}
PAT = [(a, b) for a, b in FIX.items() if a != 10]
def find(v, tol=5.):
    """places of heads: 42 42 0 0, zeros, 15 1 1 0 12 1; the time is not looked at"""
    v = np.nan_to_num(v, nan=300.); n = len(v)-31; i = np.arange(max(n, 0)); e = np.sqrt(np.mean([np.minimum(np.abs(v[i+a]-b), 60)**2 for a, b in PAT], 0)); o = []
    for k in np.argsort(e):
        if e[k] > tol: break
        if all(abs(k-q) > 20 for q, _ in o): o.append((int(k), float(e[k])))
    return sorted(o)
PER = 4; B0, B1, F0, F1 = -40, 70, -28, 56      # bytes solved; stretch of the wave used
X = np.arange(F0, F1, 1/PER); KN = kernel(X[:, None]-np.arange(B0, B1)[None]); FAR = np.r_[np.arange(B0-90, B0), np.arange(B1, B1+90)]; KF = kernel(X[:, None]-FAR[None])
def wave(y, p, k, R): s = (k+p+X)/R*4410; h = s.astype(int); q = s-h; return ((y[h]*(1-q)+y[h+1]*q)-SH)/VOL
def solve(z, v, k, fix, pull=.03, rounds=6):
    """z: heights at k+X. v: first reading, used for the far bytes and as a weak aim. fix: {place: byte}. Returns bytes B0 to B1, misfit."""
    g = np.nan_to_num(v[k+np.arange(B0, B1)]); r = z-KF@np.nan_to_num(v[k+FAR]); hold = np.zeros(B1-B0, bool); x = np.clip(g, 0, 255.)
    for a, b in fix.items(): hold[a-B0] = True; x[a-B0] = b
    wt = np.where(np.arange(B0, B1) < 0, .2, np.where(np.arange(B0, B1) >= 60, .2, pull)); use = (z > LO) & (z < HI)
    for _ in range(rounds):
        A = KN[use]; Hm = A.T@A+np.diag(wt**2); b = A.T@r[use]+wt**2*g; st = np.zeros(len(x), int)
        for _ in range(60):
            fr = ~hold & (st == 0); x = np.where(hold, x, np.where(st > 0, 255., np.where(st < 0, 0., x))); x[fr] = np.linalg.solve(Hm[np.ix_(fr, fr)], b[fr]-Hm[np.ix_(fr, ~fr)]@x[~fr]); gr = Hm@x-b
            new = np.where(fr, np.where(x < 0, -1, np.where(x > 255, 1, 0)), np.where((st < 0) & (gr < 0) | (st > 0) & (gr > 0), 0, st)); new[hold] = 0
            if (new == st).all(): break
            st = new
        m = KN@x+KF@np.nan_to_num(v[k+FAR]); u = ((z > LO) & (z < HI)) | ((z <= LO) & (m > LO+.3)) | ((z >= HI) & (m < HI-1))
        if (u == use).all(): break
        use = u
    e = np.where(use, m-z, 0); return x, np.sqrt((e**2).mean())
if __name__ == "__main__":
    # made-up records, text or zeros before, random time, a list after; read first by the old program (final.py), then here
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+"/../golden-source"); sys.dont_write_bytecode = True; sys.argv = [sys.argv[0], "."]; import final as f
    rng = np.random.default_rng(3); E = []; Q = []; R = 171.474; f.R = R
    for t in range(150):
        n = 700; b = np.zeros(n); b[::2] = rng.integers(97, 123, n//2)*(rng.random(n//2) < .8); k = 300; T = rng.integers(0, 256, 8); T[7] = 1; b[k:k+60] = 0
        for a, c in FIX.items(): b[k+a] = c
        b[k-4:k] = 64, 3, 0, 0; b[k+4:k+6] = 64, 3; b[k+8] = rng.integers(1, 256); b[k+16:k+24] = T; b[k+30:k+38] = rng.integers(0, 256, 8); b[k+38] = 18; b[k+42:k+58:4] = 1, 1, 2, 2; b[k+44:k+60:4] = 4, 4, 6, 6
        s = np.arange(int(n/R*4410)-2)/4410*R; y = np.empty(len(s))
        for i in range(0, len(s), 2000): y[i:i+2000] = kernel(s[i:i+2000, None]-np.arange(n)[None])@b
        y = np.maximum(y, LO)*VOL+SH+rng.normal(size=len(y))*.5*VOL; v, m, m0 = f.read(y, 0.); x, e = solve(wave(y, 0., k, R), v, k, FIX); E.append(x[16-B0:24-B0]-T); Q.append(v[k+16:k+24]-T)
    E = np.array(E); Q = np.array(Q); print("150 made-up heads, noise 0.5. Error of the eight time bytes, lowest first"); print("  old way : median size", np.median(abs(Q), 0).round(1), " mean", Q.mean(0).round(1)); print("  held way: median size", np.median(abs(E), 0).round(1), " mean", E.mean(0).round(1))
