"""The gliding pitch line across the cut. Each side of a cut (90 ms) is fitted with a gliding tone and its overtones; then: does the pitch meet in the middle, and do the waves of the overtones meet in step?
python -B pitch.py SIDES.npz OUT.npz : weights learnt and tested on cuts made inside the sounds (5 folds); known joins are not used."""
import sys, numpy as np
from scipy.signal import resample_poly, butter, sosfiltfilt
rng = np.random.default_rng(0); z = np.load(sys.argv[1]); M = (z["L"].astype(float) + z["R"])/2; n = 99328; D = 15; r = 2940; X = sosfiltfilt(butter(4, 90, 'high', fs=r, output='sos'), np.stack([resample_poly(m, 1, D) for m in M])); GAP = 2201/D; SK = 45; N = 264; K = 9
w = np.sin(np.pi/2*(np.arange(1024)+.5)/1024)
t = (np.arange(N) + .5)/r; f0s = np.arange(90, 211, 1.5); sl = np.arange(-300, 301, 50.)
G = np.array([(f, s) for f in f0s for s in sl]); G = G[(G[:, 0] + G[:, 1]*.09 > 75)]; Q = []
def basis(f, s): p = 2*np.pi*(f*t + s*t*t/2); e = np.exp(1j*np.arange(1, K+1)[:, None]*p); return np.concatenate([e.real, e.imag]).T
for f, s in G: Q.append(np.linalg.qr(basis(f, s))[0])
Q = np.array(Q, dtype=np.float32)
def fit(x):
    if x.std() < 1800: return np.r_[0, 100, 0, x.std() + 1, np.ones(K)].astype(complex)
    return fit_(x)
def fit_(x):          # x: N samples; pitch and glide best fitting, share explained, wave of each overtone at x[0]'s edge; the time runs away from the cut
    e = ((Q.transpose(0, 2, 1) @ x)**2).sum(1)/(x@x); i = int(e.argmax()); f, s = G[i]; best = (e[i], f, s)
    for df in (1.5, .75, .4, .2, .1, .05):
        for a, b in ((df, 0), (-df, 0), (0, df*25), (0, -df*25), (df, -df*25), (-df, df*25)):
            f2, s2 = best[1]+a, best[2]+b; q = np.linalg.qr(basis(f2, s2))[0]; v = ((q.T@x)**2).sum()/(x@x)
            if v > best[0]: best = (v, f2, s2)
    c = np.linalg.lstsq(basis(best[1], best[2]), x, rcond=None)[0]; return np.r_[best, x.std(), c[:K] - 1j*c[K:]]
def sideA(j, p): return fit(X[j][p-SK-N:p-SK][::-1])
def sideB(j, p): return fit(X[j][p+SK:p+SK+N])
ed = X.shape[1]; P0 = np.arange(SK+N+80, ed-SK-N-147-80, 30); FA = np.array([[sideA(j, p) for p in P0] for j in range(100)]); FB = np.array([[sideB(j, p+int(round(GAP))) for p in P0] for j in range(100)])
EA = np.array([sideA(j, ed) for j in range(100)]); EB = np.array([sideB(j, 0) for j in range(100)]); GP = int(round(GAP))
voi = lambda F: (F[..., 0].real > .8) & (F[..., 3].real > 1800)
def feats(A, B):      # A (a, .), B (b, .) -> differences for every pair
    T = (GP + 2*SK)/r; fa, sa, fb, sb = A[:, 1].real[:, None], -A[:, 2].real[:, None], B[:, 1].real[None], B[:, 2].real[None]      # glide in true time
    d1 = fa + sa*T - fb; d2 = fb - sb*T - fa; df = fb - fa; adv = 2*np.pi*((fa+fb)/2*T + (sa - sb)*T*T/12)
    ca = np.conj(A[:, 4:])[:, None]; cb = B[:, 4:][None]; h = np.arange(1, K+1); e = np.linspace(-1.2, 1.2, 25); W_ = np.sqrt(np.abs(ca*cb)); u = np.exp(1j*np.angle(cb/ca))*W_/W_.sum(-1, keepdims=True)
    ph = np.stack([(u*np.exp(-1j*h*(adv[..., None] + x))).sum(-1).real - .15*x*x for x in e]).max(0); lev = np.log(B[:, 3].real)[None] - np.log(A[:, 3].real)[:, None]
    return np.stack([df, d1/2 + d2/2, ph, lev], -1)
v = voi(FA) & voi(FB); print("places inside the sounds with the voice's pitch on both sides:", v.sum(), "of", v.size, f"({100*v.mean():.0f}%), in", (v.any(1)).sum(), "sounds")
print("loud ends, starts:", int((EA[:, 3].real > 1801).sum()), int((EB[:, 3].real > 1801).sum()), "| ends with a pitch line:", int(voi(EA).sum()), "| starts with a pitch line:", int(voi(EB).sum()))
print("share explained by a gliding tone and overtones, loud places, quartiles:", np.quantile(FA[..., 0].real[FA[..., 3].real > 1801], [.25, .5, .75]).round(2), "pitch, Hz:", np.quantile(FA[..., 1].real[voi(FA)], [.05, .25, .5, .75, .95]).round()); perm = rng.permutation(100); ok = np.flatnonzero(v.any(1)); from numpy.linalg import inv, slogdet
def dens(tr):
    a = [(j, k) for j in tr for k in np.flatnonzero(v[j])]; a = [a[i] for i in rng.choice(len(a), min(600, len(a)), replace=False)]; F = feats(np.array([FA[q] for q in a]), np.array([FB[q] for q in a])); J = np.array([q[0] for q in a]); T_ = np.diagonal(F).T; W_ = F[J[:, None] != J[None]]
    bins = [np.linspace(-60, 60, 41), np.linspace(-60, 60, 41), np.linspace(-.6, 1, 17), np.linspace(-2.5, 2.5, 21)]; out = []
    for i, b in enumerate(bins):
        g = lambda x: np.convolve(np.r_[0, np.histogram(np.clip(x, b[0], b[-1]), b)[0], 0] + .0, [.25, .5, .25], "same")[1:-1]; p, q = g(T_[:, i]), g(W_[:, i]); out.append((b, np.log((p/p.sum() + .003)/(q/q.sum() + .003))))
    return out
def llr(F, d, use): return sum(L[np.clip(np.digitize(np.clip(F[..., i], b[0], b[-1]-1e-9), b) - 1, 0, len(L)-1)] for i, (b, L) in enumerate(d) if i in use)
for use, nm in (((0,), "pitch level"), ((1,), "pitch with glide"), ((2,), "overtones in step"), ((1, 2), "pitch with glide + in step"), ((0, 1, 2, 3), "all four")):
    rk = []
    for fo in range(5):
        te = perm[fo::5]; d = dens(np.setdiff1d(perm, te)); 
        for rep in range(20):
            pick = [(j, rng.choice(np.flatnonzero(v[j]))) for j in ok]; F = feats(np.array([FA[q] for q in pick]), np.array([FB[q] for q in pick])); S = llr(F, d, use) + rng.normal(0, 1e-6, F.shape[:2])
            for i, j in enumerate(ok):
                if j in te: rk.append((S[i] > S[i, i]).sum() + 1)
    rk = np.array(rk); print(f"voice on both sides, {nm}: first of {len(ok)}: {100*(rk == 1).mean():.0f}%, top five {100*(rk <= 5).mean():.0f}%, mean log rank {np.log(rk).mean():.2f} (luck {np.log(np.arange(1, len(ok)+1)).mean():.2f})")
d = dens(perm); S = llr(feats(EA, EB), d, (0, 1, 2, 3)); va, vb = voi(EA), voi(EB); np.savez(sys.argv[2], S=np.where(va[:, None] & vb[None], S, 0), va=va, vb=vb)
