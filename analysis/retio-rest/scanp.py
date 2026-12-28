"""scanp.py SOUND RECORD START LONG Q T0 T1 STEP P0 P1 [P0 P1 ...] : the saw of pieces.py at every length from P0 to P1. Excess = best phase less the mean of all phases (a copy without pieces, or the same notes nearby, gives none). Printed: best lengths of each range, spreads over the rest of the range."""
import sys, numpy as np; from snd import *; from pieces import *
def excess(t, C, q, L, P, phases=24, w=9):
    x0 = t % P; r = []
    for ph in range(phases):
        x = (x0-ph*P/phases) % P; i = np.round(x*(q-1/L)*1000/SR+D).astype(int); o = (i > 25) & (i < 2*D-25); r.append([C[np.flatnonzero(o), i[o]+e].mean() for e in range(-24, 25, 3)])
    r = np.array(r); v = np.stack([np.convolve(z, np.ones(w//3)/(w//3), "valid") for z in r]); E = v-v.mean(0); i, j = np.unravel_index(E.argmax(), E.shape); return E[i, j], i*P/phases, j*3-24+3
if __name__ == "__main__":
    a = np.load(sys.argv[1]).astype(float) if sys.argv[1].endswith("npy") else read(sys.argv[1]); L, q, t0, t1, step = [float(v) for v in sys.argv[4:9]]; b = shift(read(sys.argv[2]), float(sys.argv[3]), 0, len(a)); t, C = cmap(a, b, q, L, t0, t1); g = np.isfinite(C[:, 0]); t, C = t[g]-W/2+W/2, C[g]; R = [float(v) for v in sys.argv[9:]]
    print(sys.argv[1].split("/")[-1], "q %.4f, %.4f long, %g to %g s" % (q, L, t0, t1))
    for p0, p1 in zip(R[::2], R[1::2]):
        P = np.arange(p0, p1+1e-6, step); E = np.array([excess(t, C, q, L, p) for p in P]); z = (E[:, 0]-np.median(E[:, 0]))/(1.48*np.median(np.abs(E[:, 0]-np.median(E[:, 0])))); o = np.argsort(-z)[:6]; print("  %6.0f to %6.0f: " % (p0, p1)+"  ".join("%.1f (%.1f; begins %.0f, %+d ms)" % (P[i], z[i], E[i, 1], E[i, 2]) for i in o), flush=True)
