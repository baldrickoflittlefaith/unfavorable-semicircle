"""grid.py NAME RATE START LENGTH TURN : values read at RATE; mean by place in the turn, right and wrong rates; likeness by lag and place. Run: PYTHON -B grid.py GOLDEN 163.7533 1400 600 12"""
import sys; from lib import *
def values(x, R, p=0., t0=0.):
    """Heights at t0 + (i+p)/R seconds, joined by the four-point curve (the sound is far finer than the grid)."""
    n = int((len(x)/FS-t0)*R)-3; t = (t0+(np.arange(n)+p)/R)*FS; i = t.astype(int); i = np.clip(i, 1, len(x)-3); f = t-i; a, b, c, d = x[i-1], x[i], x[i+1], x[i+2]
    return b+.5*f*(c-a+f*(2*a-5*b+4*c-d+f*(3*(b-c)+d-a)))
def bymean(v, T): v = v[:len(v)//T*T].reshape(-1, T); return v.mean(0), v.std()/np.sqrt(len(v))
if __name__ == "__main__":
    n, R, a, d, T = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]); x = read(n, a, d)
    for q in (1, 1.003, .997, 1.0011, .9989):
        s = [np.ptp(bymean(values(x, R*q, p), T)[0])/bymean(values(x, R*q, p), T)[1] for p in np.arange(0, 1, .125)]; print("rate %.4f: spread of the %d means over their error, by start: %s" % (R*q, T, " ".join("%.0f" % k for k in s)))
    for p in np.arange(0, 1, .25):
        v = values(x, R, p)*128+128; m, e = bymean(v, T); print("start %.2f means (error %.2f): %s" % (p, e, " ".join("%.1f" % k for k in m)))
        w = v[:len(v)//T*T]; w = w-w.mean(); 
        print("   likeness by lag 1..%d: %s" % (2*T, " ".join("%.2f" % np.corrcoef(w[:-k], w[k:])[0, 1] for k in range(1, 2*T+1))))
        for L in ((1, 2, 3, 4) if T < 12 else (2, 3, 4, 6, 8)):
            g = w[:len(w)//T*T-T].reshape(-1, T); h = w[L:L+g.size].reshape(-1, T); print("   lag %d by place: %s" % (L, " ".join("%.2f" % np.corrcoef(g[:, j], h[:, j])[0, 1] for j in range(T))))
