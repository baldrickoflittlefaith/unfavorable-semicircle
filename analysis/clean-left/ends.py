"""ends.py HELD.npz bestfit1252.txt : the odd lines and both ends of the left pattern, whole stretch as one row of 32,981 values. Prints the free places as read in four copies. Run: PYTHON -B ends.py"""
import sys; from lib import *; import read2 as R2
from solve import FS
pr = R2.predict("cp437", sys.argv[2]); pos = R2.pairs(); N = 767; CUT = .9545
def base():
    """One loop by place in the list order: index 0 = character 1 (place 701). Unknown places nan."""
    v = np.full(N, np.nan)
    for c, k in pos.items():
        k = (k-701) % N; v[k] = pr[c]; v[(k+1) % N] = 13; v[(k+2) % N] = 10
    for k in R2.FREE: v[(k-701) % N] = np.nan
    return v
def h(t): return np.sinc(CUT*t)*CUT
COP = [(1, "webm", 667., 998.5, .7670, 338246.985), (0, "webm", 724.6, 1056., .7841, 338246.985), (2, "webm", 719.9, 1051.3, .7520, 338246.985), (1, "webm", 168., 339., .8233, 173459.992)]
def local(x, s, sp, seq, lo, hi, gain=1.0055, W=150, per=8):
    """Free values lo..hi-1; seq gives all values (128 = silence outside)."""
    a, b = lo-12, hi+12; u = a+(np.arange((b-a)*per)+.5)/per; y = np.interp(s*FS+u*sp, np.arange(len(x)), x)/gain; k = np.arange(a-W, b+W); q = np.array([seq(i) for i in k])-128.; A = h(u[:, None]-k[None]); F = (k >= lo) & (k < hi); q[F] = 0; r = y-A@q; fl = y < -127.2; use = ~fl; B = A[:, F]
    for _ in range(8):
        w = np.linalg.solve(B[use].T@B[use]+1e-4*np.eye(F.sum()), B[use].T@r[use]); m = B@w-r; new = ~fl | (m > .3)
        if (new == use).all(): break
        use = new
    ms = np.where(fl, np.maximum(m, 0), m); return w+128, np.sqrt((ms**2).mean())
if __name__ == "__main__":
    v = base(); odd = [i for i in range(N) if np.isnan(v[i])]; print("free in the loop, counted from character 1:", odd[0], "to", odd[-1]); X = [(left(video(c[0], c[1]), c[2], c[3]), c) for c in COP]
    z = np.load(sys.argv[1]); b = z["b"]; w = v.copy()
    for i in odd: w[i] = b[(i+701) % N]
    def show(name, seq, lo, hi, L=0):
        for x, c in X:
            q, e = local(x, c[4], c[5]/N, seq, lo+L, hi+L); print("%-28s CLEAN %d %3.0f s misfit %.2f: " % (name, c[0], c[2], e)+" ".join("%.1f" % t for t in q))
    # the timeline: value i of the stretch; play 1 = values 0 to E-1, then plays of 767 from E on
    for E in (699, 700, 701, 702, 703):
        def seq(i, E=E): return 128. if i < 0 or i >= 43*N else w[i] if i < E else w[(i-E) % N]
        r = [local(x, c[4], c[5]/N, seq, 660, 661)[1] for x, c in X]; e = []
        for x, c in X:
            u = 640+(np.arange(1000)+.5)/8; k = np.arange(400, 1000); y = np.interp(c[4]*FS+u*c[5]/N, np.arange(len(x)), x)/1.0055; m = h(u[:, None]-k[None])@(np.array([seq(i) for i in k])-128.); d = np.where(y < -127.2, np.maximum(m-y, 0), m-y); e.append(np.sqrt((d**2).mean()))
        print("first play of %d values: miss of the made wave round its end" % E, np.round(e, 2).tolist())
    E = 701; seq = lambda i: 128. if i < 0 or i >= 43*N else w[i] if i < E else w[(i-E) % N]
    show("first values", seq, 0, 9); show("odd lines, play 1", seq, 93-1, 116); show("end of play 1", seq, 690, 716); show("odd lines, play 20", seq, 92, 116, E+19*N); show("end of a play in the middle", seq, 754, 776, E+20*N); show("last values", seq, 43*N-70, 43*N)
