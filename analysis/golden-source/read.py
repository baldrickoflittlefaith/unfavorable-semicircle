"""read.py DIR RATE [RUN ...] : values of the source on its grid, the start followed from window to window. -> DIR/val_RUN.npy (value, misfit of its window, time in the run)"""
import sys; from rate import *; floor.CUT = .9477
def follow(x, R, n=60, hop=20, starts=16, pen=1.2):
    """start of the grid per window (in values, unwrapped), by the misfit and a cost for moving"""
    t0 = .3; J = int((len(x)/4410.-t0*2-(n+20)/R)*R/hop); G = np.arange(starts)/starts; E = np.array([[floor.fit(x, t0+j*hop/R, R, p, n)[0] for p in G] for j in range(J)])
    C = np.minimum(E-E.min(1)[:, None], 4)/(1+E.min(1))[:, None]; S = 3*starts; v = np.zeros(S); K = []; d = np.abs(np.arange(S)[:, None]-np.arange(S)[None])/starts*pen*4
    for j in range(J): w = v[:, None]+d; i = w.argmin(0); v = w[i, np.arange(S)]+np.tile(C[j], 3); K.append(i)
    p = [int(v.argmin())]
    for i in K[::-1]: p.append(int(i[p[-1]]))
    return t0, np.array(p[::-1][1:])/starts-1, E
def read(x, R, n=60, hop=20):
    t0, p, E = follow(x, R, n, hop); V = []; k0 = 0
    for j in range(len(p)):
        # the middle 20 values of each window
        m, v = floor.fit(x, t0+j*hop/R, R, p[j]-np.floor(p[j]), n); a = int(np.floor(p[j])); idx = j*hop+20+a
        for i in range(hop): V.append((idx+i, v[20+i], m, t0+(j*hop+20+i+p[j]-a)/R))
    V = np.array(V); u, i = np.unique(V[:, 0], return_index=True); return V[i], p, E
if __name__ == "__main__":
    R = float(sys.argv[2]); runs = sys.argv[3:] or [g[-9:-4] for g in sorted(glob.glob(sys.argv[1]+"/run_*.npy"))]
    for g in runs:
        x = np.load(sys.argv[1]+"/run_%s.npy" % g).astype("f8"); V, p, E = read(x, R); np.save(sys.argv[1]+"/val_%s.npy" % g, V); print("run %s: %6d values, misfit %.2f / %.2f (90%%), start wanders %.2f to %.2f" % (g, len(V), np.median(V[:, 2]), np.percentile(V[:, 2], 90), p.min(), p.max()), flush=True)
