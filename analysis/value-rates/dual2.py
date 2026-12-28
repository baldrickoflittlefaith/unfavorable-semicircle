"""dual2.py : DUAL's noise as whole numbers of 0.00537."""
import numpy as np; from values import *
Q = .00537
def vals(a, d): x, sr = load("DUAL 0", "L", a, d); H, y, ph, B, up = fold(x, sr, 5000.); return read(y, sr, 5000., ph, B, up)
for a, d in ((156, 6), (321.5, 6)):
    v = vals(a, d); off = np.angle(np.exp(2j*np.pi*v/Q).mean())/2/np.pi; n = np.rint(v/Q-off).astype(int); r = np.flatnonzero(np.diff(n))+1; L = np.diff(np.r_[0, r, len(n)]); print(f"pause {a} s: miss from whole numbers {np.sqrt(np.mean((v/Q-off-n)**2)):.2f} step (even spread gives 0.29); numbers", dict(zip(*[q.tolist() for q in np.unique(n, return_counts=True)])), "runs:", [(int(n[i]), int(l)) for i, l in zip(np.r_[0, r], L) if l > 60][:40])
v = vals(2, 128); off = np.angle(np.exp(2j*np.pi*v/Q).mean())/2/np.pi; f = v/Q-off; print("machine: agreement with the step %.3f (chance %.3f); miss %.2f; numbers from %d to %d" % (abs(np.exp(2j*np.pi*v/Q).mean()), 1/np.sqrt(len(v)), np.sqrt(np.mean((f-np.rint(f))**2)), f.min(), f.max()))
u = v-v.mean(); A = np.fft.irfft(np.abs(np.fft.rfft(u, 2*len(u)))**2)[:320000]; A /= A[0]; o = []
for i in np.argsort(-A[60:])+60:
    if all(abs(i-q) > 30 for q in o): o.append(int(i))
    if len(o) == 10: break
print("best lags (values):", [(i, round(float(A[i]), 2)) for i in o]); F = np.abs(np.fft.rfft(u*np.hanning(len(u))))**2; g = np.fft.rfftfreq(len(u), 1/5000); o = []
for i in np.argsort(-F):
    if all(abs(g[i]-q[0]) > 1 for q in o): o.append((float(g[i]), 10*np.log10(F[i]/F.max())))
    if len(o) == 14: break
print("strongest tones, Hz (dB):", " ".join("%.3f(%.0f)" % q for q in o)); b = [q[0] for q in o]; print("periods in values:", " ".join("%.3f" % (5000/q) for q in b))
