"""read_first_try.py (kept: failed on the seams, only its kern() is used) OUT.npz [n kind a b start round] : steps 1b and 2. Joins the 43 plays of CLEAN's left pattern into one piece and solves for its values. TURN=3 sets how many values make a turn. Run: PYTHON -B read.py OUT.npz"""
import sys, os; from lib import *
from scipy.optimize import nnls
TURN = float(os.environ.get("TURN", 3)); Q = 1024/767*3/TURN; C, W = float(os.environ.get('CUT', 1)), 0.                 # one value, in 1/1024 of a round
def piece(x, s, r, per=6):
    """u = place in 1/1024 of a round from the start of a play; one row for each play."""
    i = np.arange(len(x)); un = (np.arange(0, 1112*per)+.5)/per; st = [0.]+[936.+1024*m for m in range(42)]; ln = [936.]+[1024.]*41+[1112.]; al = []
    for a, l in zip(st, ln):
        y = np.interp(s+(a+un)*r/1024, i, x); y[(un > l-.8) | (un < .8)] = np.nan; al.append(y)
    return un, np.array(al)
def kern(t, c, w):
    """Band-limited joining: cut at c of the highest pitch, raised-cosine width w."""
    q = 1-(2*w*c*t)**2; s = np.abs(q) < 1e-6; q = np.where(s, 1, q); return np.sinc(c*t)*c*np.where(s, np.pi/4, np.cos(np.pi*w*c*t)/q)
def solve(u, y, p0, q, c, w, N, off=0, floor=.8, it=4):
    """Values off, off+1, ... (0 = lowest, none below) at places p0+q*k. y = height+128. Places at the floor count only where the model rises over it."""
    A = kern((u[:, None]-p0)/q-np.arange(off, off+N)[None], c, w); fl = y < floor; use = ~fl
    for _ in range(it):
        B = A[use]; G = B.T@B+1e-4*np.eye(N); L = np.linalg.cholesky(G); b = nnls(L.T, np.linalg.solve(L, B.T@y[use]), maxiter=50*N)[0]; m = A@b; new = (~fl) | (m > y+.3)
        if (new == use).all(): break
        use = new
    return b, m, np.where(fl, np.maximum(m-y, 0), m-y)
def search(u, y, N, q):
    """Only the start is free. Clock 100 values a second in the last stretch (441 samples), kernel at full width."""
    f = lambda p: np.sqrt((solve(u, y, p, q, C, W, N, it=3)[2][10:-60]**2).mean()); t = sorted((f(p), p) for p in q*np.arange(0, 1, .1)); best = t[0]; print("  start, tenths of a value, misfit:", " ".join("%.1f: %.3f" % (p/q, e) for e, p in sorted(t, key=lambda v: v[1])))
    for d in (.05, .025, .0125, .006): best = min([best]+[(f(best[1]+g*q), best[1]+g*q) for g in (-d, d)])
    return best[0], (best[1], C, W, 0.)
if __name__ == "__main__":
    out = sys.argv[1]; n, kind, a, b_, s, r = (int(sys.argv[2]), sys.argv[3], *map(float, sys.argv[4:8])) if len(sys.argv) > 2 else (1, "webm", 667., 998.5, .7670, 338246.985)
    x = left(video(n, kind), a, b_); un, al = piece(x, s*FS, r); g = np.isfinite(al).sum(0) > 0; md = np.full(len(un), np.nan); md[g] = np.nanmedian(al[:, g], 0)
    e = np.sqrt(np.nanmean((al-md)**2, 1)); print("CLEAN %d %s %g s, turn of %g values. Plays against the middle of all, root mean square in steps: first %.2f, last %.2f, others %.2f to %.2f" % (n, kind, a, TURN, e[0], e[-1], e[1:-1].min(), e[1:-1].max()))
    u, y = un[g], md[g]+128.; N1 = int(400*TURN/3); h = u < N1*Q; (e, (p, c, w, z)) = search(u[h], y[h], N1+4, Q); q = Q*(1+z)
    print("  first half: misfit of the wave %.3f step; start %.3f value, cut-off %.3f, taper %.3f, clock %+.6f" % (e, p/q, c, w, -z)); N = int(np.ceil((u[-1]-p)/q))+1; b, m, ms = solve(u, y, p, q, c, w, N); k = np.arange(N); sec = (k > N1+6) & (k < N-6); us = (u > p+q*(N1+6)) & (u < u[-1]-6*q)
    d = np.abs(b-np.round(b)); print("  second half, not used for the choice: misfit %.3f step; distance to whole numbers %.3f (chance 0.289), %d of %d within 0.25; both halves %.3f" % (np.sqrt((ms[us]**2).mean()), np.sqrt((d[sec]**2).mean()), (d[sec] < .25).sum(), sec.sum(), np.sqrt((d[3:-6]**2).mean())))
    np.savez(out, b=b, u=u, y=y, m=m, par=[p, q, c, w])
    for i in range(0, N, 24): print("%4d " % i+" ".join("%6.1f" % v for v in b[i:i+24]))
