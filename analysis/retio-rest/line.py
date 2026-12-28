"""line.py SOUND STRAIGHT.npz PIECE [T0 T1] : the falling layer's lines, each followed by the course p(t), brought to 0 Hz, 80 Hz wide; jumps of phase (against the mean of 6 ms before and after) and dips of strength, folded at PIECE and at 400 other lengths. The strongest rows of the straightened picture are taken, up to six."""
import sys, numpy as np; from snd import *; from straight import move; from scipy.signal import firwin, fftconvolve
from joins import prof, agree
a = read(sys.argv[1]); z = np.load(sys.argv[2]); P = float(sys.argv[3]); t, p = z["t"], z["p"]; T0, T1 = [float(v) for v in sys.argv[4:6]] if len(sys.argv) > 5 else (t[0]+1, t[-1]-1); R = move(z["o"], p*8); av = np.nansum(np.maximum(np.nan_to_num(R), 0)**2, 1); u = []
for i in np.argsort(-av):
    if all(abs(i-j) > 6 for j in u): u.append(i)
    if len(u) == 6: break
n = np.arange(int(T0*SR), int(T1*SR)); pt = np.interp(n/SR, t, p); b = min(p.min(), 0); J = 0; D = 0; h = firwin(1323, 40, fs=SR); k = int(.006*SR); out = []
for r in u:
    f = 100*2**(((r/8+b)-pt)/12); ok = (f > 110) & (f < 720); q = np.exp(-2j*np.pi*np.cumsum(f)/SR); e = fftconvolve(a[n]*q, h, "same")
    m0 = np.roll(e, k)+np.roll(e, k//2); m1 = np.roll(e, -k)+np.roll(e, -k//2); w = np.minimum(np.abs(m0), np.abs(m1)); loc = fftconvolve(np.abs(e), np.ones(8821)/8821, "same"); g = ok & (w > .8*loc) & (loc > np.percentile(loc[ok], 60) if ok.any() else False)
    ph = np.abs(np.angle(m1*np.conj(m0)*np.exp(-1j*np.angle(fftconvolve(m1*np.conj(m0), np.ones(4411)/4411, "same"))))); out.append((r/8, 100*g.mean(), np.median(ph[g]) if g.any() else 0)); J = J+np.where(g, ph-(np.median(ph[g]) if g.any() else 0), 0); D = D+np.where(ok & (loc > np.percentile(loc[ok], 60) if ok.any() else False), np.log(np.abs(e)/loc+.05), 0)
print(sys.argv[1].split("/")[-1][:16], "%g-%g s; rows (semitones), share of time used, middle phase step:" % (T0, T1), " ".join("%.2f:%.0f%%:%.2f" % q for q in out)); rng = np.random.default_rng(1); O = rng.uniform(1600, 2150, 400); O = O[np.abs(O-P) > 4]
for nm, v in (("phase", J), ("strength", D)):
    m = len(v)//16; v = v[:m*16].reshape(m, 16).mean(1); v = v-v.mean(); q = lambda L: (lambda z: (agree(z), np.ptp(z.mean(0))/v.std()))(prof(v, L, 0, m, n=24)); w = np.array([q(L) for L in O]); s = q(P); print("  %-9s quarters agree %.2f (others top %.2f, place %d of %d) | swing %.3f (others middle %.3f, top %.3f, place %d)" % (nm, s[0], w[:, 0].max(), 1+(w[:, 0] > s[0]).sum(), len(w)+1, s[1], np.median(w[:, 1]), w[:, 1].max(), 1+(w[:, 1] > s[1]).sum()))
