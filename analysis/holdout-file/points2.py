"""points2.py LETTERS.npz KEY.npy OUT.npz [RATE] : as points.py, for a wave that was cut flat after its points were joined. Rules: held, line, cubic, sinc (band-limited to half the rate, 24 points wide)."""
import sys, numpy as np
from scipy import sparse; from scipy.sparse.linalg import splu
d = np.load(sys.argv[1]); A = d["avg"].astype(float); pad = int(d["pad"]); fs = int(d["fs"]); key = np.load(sys.argv[2], allow_pickle=True).item(); G = sorted(key); r = float(sys.argv[4]) if len(sys.argv) > 4 else 5000.; n = int(1.0001390*fs); m0 = 30; NP = 5002; H = 12
def basis(rule, ph, k0=0):
    t = (np.arange(m0, n-m0)-ph)*r/fs; i = np.floor(t).astype(int); f = t-i
    if rule == "held": W = [(0, np.ones_like(f))]
    elif rule == "line": W = [(0, 1-f), (1, f)]
    elif rule == "cubic": W = [(-1, (-f+2*f*f-f**3)/2), (0, (2-5*f*f+3*f**3)/2), (1, (f+4*f*f-3*f**3)/2), (2, (f**3-f*f)/2)]
    else: W = [(o, np.sinc(f-o)*np.cos(np.pi*(f-o)/2/(H+.01))**2) for o in range(-H+1, H+1)]
    R = np.arange(len(t)); O = H; return sparse.csc_matrix((np.concatenate([w for _, w in W]), (np.tile(R, len(W)), np.concatenate([i+o+O for o, _ in W]))), shape=(len(t), int(t[-1])+2+2*H))
def fit(B, y, lo=-.90, hi=.90, L=.945, it=60, lam=2e-3):
    top, bot = y > hi, y < lo; Q = splu((B.T@B+lam*sparse.eye(B.shape[1])).tocsc()); z = np.clip(y, -L, L); v = Q.solve(B.T@z)
    for _ in range(it): c = B@v; z = np.where(top, np.maximum(c, L), np.where(bot, np.minimum(c, -L), y)); v = Q.solve(B.T@z)
    e = np.clip(B@v, -L, L)-np.clip(y, -L, L); return v, float(np.sqrt(np.mean(e[~top & ~bot]**2))), float(np.sqrt(np.mean(e**2)))
if __name__ == "__main__":
    RU = ("held", "line", "cubic", "sinc"); T = [2, 5, 3, 6, 15]; PH = np.arange(20)/20*fs/r; print("miss where the wave is not cut; best place, and median of the 20 places")
    for g in T: print("%-4r" % key[g], end=""); 
    print()
    for g in T:
        y = A[g][pad+m0:pad+n-m0][:14000]; o = []
        for rule in RU: M = [fit(basis(rule, ph)[:14000], y)[1] for ph in PH]; o.append("%s %.4f at %.2f (%.4f)" % (rule, min(M), PH[int(np.argmin(M))], np.median(M)))
        print("%-4r" % key[g], "   ".join(o), "  share not cut %.2f" % np.mean(abs(y) < .9), flush=True)
