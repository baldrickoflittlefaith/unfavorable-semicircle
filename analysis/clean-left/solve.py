"""solve.py : the 767 values of one round of CLEAN's left pattern, as a closed loop, without any text. Run: PYTHON -B solve.py OUT.npz [n kind a b start round]
Wave of the loop = sum of pitches 0 to K of the round (K free); only places above the floor count, at the floor the wave may lie anywhere below. Start found from the misfit of the wave."""
import sys; from lib import *
from scipy.optimize import nnls
N = 767
def loop(n, kind, a, b, s, r, per=8):
    x = left(video(n, kind), a, b); i = np.arange(len(x)); M = N*per; R = np.array([np.interp(s*FS+r*(m+(np.arange(M)+.5)/M), i, x) for m in range(1, 42)]); return (np.arange(M)+.5)/per, np.median(R, 0)+128, R+128
def matrix(u, p, K, dn=N):
    t = (u[:, None]-p-np.arange(dn)[None])/dn; s = np.sin(np.pi*t); return np.where(np.abs(s) < 1e-9, 2*K+1, np.sin(np.pi*(2*K+1)*t)/np.where(np.abs(s) < 1e-9, 1, s))/dn
def fit(u, y, p, K, floor=.8, it=5, lam=1e-3, use=None):
    A = matrix(u, p, K); fl = y < floor; use = ~fl if use is None else use
    for _ in range(it):
        B = A[use]; L = np.linalg.cholesky(B.T@B+lam*np.eye(N)); b = nnls(L.T, np.linalg.solve(L, B.T@y[use]), maxiter=60*N)[0]; m = A@b; new = (~fl) | (m > y+.3)
        if (new == use).all(): break
        use = new
    return b, m, np.where(fl, np.maximum(m-y, 0), m-y), use
if __name__ == "__main__":
    out = sys.argv[1]; arg = (int(sys.argv[2]), sys.argv[3], *map(float, sys.argv[4:8])) if len(sys.argv) > 2 else (1, "webm", 667., 998.5, .7670, 338246.985)
    u, y, R = loop(*arg); f = lambda p, K: np.sqrt((fit(u, y, p, K, it=2)[2]**2).mean())
    t = sorted((f(p, 366), p) for p in np.arange(0, 1, .1)); best = t[0][1]; print("CLEAN %d %s %g s" % arg[:3], "misfit at starts 0.0 to 0.9:", " ".join("%.2f" % e for e, p in sorted(t, key=lambda v: v[1])))
    K = 366
    for d in (.05, .02, .01, .005, .002):
        best = min((f(best+g*d, K), best+g*d) for g in (-2, -1, 0, 1, 2))[1]
        if d == .02: K = min((f(best, k), k) for k in range(354, 384, 3))[1]
    b, m, ms, use = fit(u, y, best, K, it=8); print("  start %.3f value, highest pitch %d of 383.5 (%.1f%%), misfit of the wave %.3f step" % (best, K, K/3.835, np.sqrt((ms**2).mean())))
    print("  first half %.3f, second half %.3f; at the floor %.1f%% of the places" % (*[np.sqrt((h**2).mean()) for h in np.array_split(ms, 2)], 100*(y < .8).mean())); np.savez(out, b=b, u=u, y=y, m=m, p=best, K=K)
    for i in range(0, N, 24): print("%4d " % i+" ".join("%6.1f" % v for v in b[i:i+24]))
