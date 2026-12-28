"""tone.py : change 2 of CHECKS.txt. The right side beneath the voice as a tone f that runs on by itself, throbbing at b. Fitted to three pauses, laid on the fourth."""
from common import *
from scipy.optimize import minimize
X = dec(LOCK, 2, 0, 62); D = 48; r = SR//D; y0 = bp(X[:, 1], 15, 330)[::D]; Q = [(p//D+5, q//D-5) for p, q in PAUSES]
def freqs(f, b, H=5):
    "all h*f+n*b; a tone within 0.15 Hz of an earlier one is left out"
    o = []
    for h in range(0, H+1):
        for n in range(-90, 91):
            v = h*f+n*b
            if 18 < v < 325 and abs(n*b) < (32 if h else 325): o.append(v)
    o = np.sort(np.array(o)); return o[np.r_[True, np.diff(o) > .15]]
def basis(t, f): w = 2*np.pi*f[None]*(t[:, None]-29500)/r; return np.hstack([np.cos(w), np.sin(w)])
def solve(y, R, f, ridge=3e-3):
    t = np.concatenate([np.arange(p, q) for p, q in R]); A = basis(t, f); v = np.concatenate([y[p:q] for p, q in R]); G = A.T@A; c = np.linalg.solve(G+ridge*len(t)*np.eye(len(G)), A.T@v); return c, 1-((v-A@c)**2).sum()/(v@v)
def best(y, R, H=2):
    s = max(((solve(y, R, freqs(f, b, H))[1], f, b) for f in np.arange(57.3, 58.9, .025) for b in np.arange(4.03, 4.09, .005)), key=lambda z: z[0])
    m = minimize(lambda z: -solve(y, R, freqs(z[0], z[1], H))[1], s[1:], method="Nelder-Mead", options=dict(initial_simplex=[s[1:], (s[1]+.01, s[2]), (s[1], s[2]+.002)], xatol=1e-5, fatol=1e-7)); return m.x[0], m.x[1], -m.fun
full = np.arange(1, 260)*SR/35514; full = full[(full > 18) & (full < 325)]
def report(y, nm):
    f, b, e = best(y, Q); print(f"{nm}: tone {f:.4f} Hz = {SR/f:.2f} samples, throb {b:.5f} Hz = {SR/b:.1f} samples, tone/throb {f/b:.4f}, explained {e:.3f}, tones used {len(freqs(f, b, 2))} (loop: {len(full)})"); B = []
    for k in range(4):
        R = Q[:k]+Q[k+1:]; ff, bb, _ = best(y, R); t = np.arange(*Q[k]); v = y[t]; q = [cor(v, basis(t, g)@solve(y, R, g)[0]) for g in (freqs(ff, bb, 2), full)]; B.append((ff, bb)); print(f"  without pause {k+1}: tone {ff:.4f}, throb {SR/bb:.1f}; laid on that pause: two clocks {q[0]:.3f}, loop {q[1]:.3f}")
    B = np.array(B); s = np.sqrt(3/4*((B-B.mean(0))**2).sum(0)); print(f"  error from leaving one out: tone {s[0]:.4f} Hz, throb {s[1]:.5f} Hz = {SR/b*s[1]/b:.1f} samples ({100*s[1]/b:.3f}%)"); return f, b
f, b = report(y0, "beneath the voice"); np.save(W+"tone.npy", [f, b])
rng = np.random.default_rng(1)
for i in range(3):
    F = np.fft.rfft(y0); n = len(F); w = np.abs(np.fft.rfft(np.where(np.isin(np.arange(len(y0)), np.concatenate([np.arange(p, q) for p, q in Q])), y0, 0))); z = np.fft.irfft(w*np.exp(2j*np.pi*rng.random(n)), len(y0)); report(z, f"control {i+1}, shuffled phases")
