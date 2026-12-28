"""R6, third part.  PYTHON -B o_rest.py > o_rest.txt     writes DEPTH-left-less-right.mp3"""
from o_lib import *; from scipy.linalg import solve_toeplitz
z = np.load(os.environ["SIDES"]); q = 5; r = R//q; L, Rr = [np.stack([resample_poly(x, 1, q) for x in bp(z[s].astype(float)/32768, 60, 4000)]) for s in "LR"]; c = slice(300, -300); L, Rr = L[:, c], Rr[:, c]; h = 44
fl = [i for i in range(101) if SEQ[i] >= 0]; ks = [SEQ[i] for i in fl]
g = (L*Rr).sum(1)/(L*L).sum(1); D = Rr-g[:, None]*L
ac = lambda a, b: sum(np.correlate(y, x, "full")[len(x)-1-h:len(x)+h] for x, y in zip(a, b)); A = np.zeros(2*h+1); full = sum(np.correlate(x, x, "full")[len(x)-1:len(x)+2*h] for x in L); w = solve_toeplitz(full*np.r_[1.0001, np.ones(2*h)], ac(L, D)); F = D-np.stack([np.convolve(x, w, "same") for x in L]); e = lambda x: db((x**2).sum()/(L**2).sum())
print(f"rest {e(D):.1f} dB under the sound; after one filter for all pieces {e(F):.1f} dB (rival a predicts far less)")
m = int(.35*r); s_ = lambda x: db(np.convolve(x**2, np.ones(m)/m, "valid")[::r//20]+1e-14); rows_ = []; cc = []; hit = []
B = [bp(np.stack(x), 100, 4000) for x in (L, F)]
def bpr(x, u, v): n = x.shape[-1]; X = np.fft.rfft(x); f = np.arange(X.shape[-1])*r/n; return np.fft.irfft(X*((f > u) & (f < v)), n)
Lb, Fb = bpr(L, 250, 3000), bpr(F, 250, 3000)
for i, k in zip(fl, ks):
    a, b = s_(Lb[k]), s_(Fb[k]); cc.append(np.corrcoef(a, b)[0, 1]); up = (b-np.median(b) > 6) & (a-np.median(a) < 3); hit.append((i, round(float((b-np.median(b))[up].max()), 1)) if up.any() else None)
hit = [x for x in hit if x]; print(f"loudness of the rest and of the sound, 250 to 3,000 Hz, go together at {np.median(cc):.2f} (middle of 100; 10/90% {np.percentile(cc, 10):.2f}, {np.percentile(cc, 90):.2f})"); print("pieces with a part of its own (file, dB):", len(hit), hit)
v = np.array([db((Fb[k]**2).sum()/(Lb[k]**2).sum()) for k in ks]); G = np.array([g[k] for k in ks]); print("along the time line, ten files each: rest in dB", [round(float(np.median(v[a:a+10])), 1) for a in range(0, 100, 10)], "factor", [round(float(np.median(G[a:a+10])), 3) for a in range(0, 100, 10)])
ph = []
for k in ks[:]:
    X, Y_ = [np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x[k], 1024)[::512]*np.hanning(1024), axis=1) for x in (L, Rr)]; ph.append((X.conj()*Y_).sum(0))
ph = np.sum(ph, 0); f = np.arange(513)*r/1024; u = (f > 100) & (f < 2000); print("time between the sides from the phase, 100 to 2,000 Hz: %.4f ms"%(1000*(np.angle(ph[u])*f[u]*np.abs(ph[u])).sum()/(2*np.pi*(f[u]**2*np.abs(ph[u])).sum())))
J = np.zeros(int(101*STEP/q)+10); 
for i, k in zip(fl, ks): x = F[k]*np.minimum(1, np.minimum(np.arange(F.shape[1]), np.arange(F.shape[1])[::-1])/80); a = int(i*STEP/q)+300; J[a:a+len(x)] = x
save(H/"DEPTH-left-less-right.mp3", resample_poly(J, q, 1)/np.quantile(np.abs(J), .9995)*.5 if False else np.clip(resample_poly(J, q, 1)/np.quantile(np.abs(J), .9995), -1, 1))
