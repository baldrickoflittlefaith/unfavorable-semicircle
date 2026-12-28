"""levels.py DIR: the true height of the slow columns of the function table. The means of the 12 places are a wave that repeats every 12 values, so they hold only the pitches 5,000/12 x 1..6 Hz (and 0). The making of the sound changed each of these by a fixed amount.
Known: places 3, 7, 11 = 0, low bytes of begin/end 120, middle bytes 127.5 on average, low byte of unwind 126, high bytes of begin and end equal. Solved together for all windows: the 5 changes (size and phase), and in each window the high byte of begin, the middle and high byte of unwind."""
import sys, numpy as np, scipy.optimize as so
D = sys.argv[1]; W = []; pos = []
for nm, a0, a1, n, base in (("BRINE_3", 31800, 74900, 900, 0), ("BRINE_0", 100, 8500, 900, 74995)):
    v = np.load(f"{D}/{nm}.npy").astype(float)
    for a in range(a0, a1-n+1, n):
        q = v[1+12*a:1+12*(a+n)].reshape(-1, 12)
        if q.std(0)[[3, 7, 11]].max() > .8*q.std(0)[[0, 4]].min(): continue          # the hidden recording
        W.append(np.fft.rfft(q.mean(0))/6); pos.append(base+a+n/2-31640)
W = np.array(W); pos = np.array(pos); N = len(W)
def model(x):
    g = x[:5]+1j*x[5:10]; h, u9, u10 = x[10:].reshape(3, N); p = np.zeros((N, 12)); p[:, 0] = p[:, 4] = 120; p[:, 1] = p[:, 5] = 127.5; p[:, 2] = p[:, 6] = h; p[:, 8] = 126; p[:, 9] = u9; p[:, 10] = u10; return np.fft.rfft(p, axis=1)[:, 1:6]/6*g/70
def res(x): r = (model(x)-W[:, 1:6]); return np.r_[r.real.ravel(), r.imag.ravel()]*70
best = None
for h1 in (100, 180, 240):
    for u in (60, 180):
        x0 = np.r_[np.ones(5), np.zeros(5), np.linspace(0, h1, N), np.full(N, 127.), np.full(N, float(u))]; lo = np.r_[np.zeros(5), -2*np.ones(5), np.full(3*N, -20)]; hi = np.r_[4*np.ones(5), 2*np.ones(5), np.full(3*N, 275)]; lo[10:] = -20
        r = so.least_squares(res, x0, bounds=(lo, hi), loss="soft_l1", f_scale=3); print("start", h1, u, "cost", round(r.cost, 1), "last high byte", r.x[10+N-1].round(1)); best = r if best is None or r.cost < best.cost else best
x = best.x; print("changes at 417..2083 Hz, dB", np.round(20*np.log10(abs(x[:5]+1j*x[5:10])), 1).tolist(), "phase", np.round(np.angle(x[:5]+1j*x[5:10]), 2).tolist(), "left over, levels", round(float(np.sqrt(np.mean(res(x)**2))), 1))
h, u9, u10 = x[10:].reshape(3, N)
for i in range(0, N): print(f"row {pos[i]:7.0f} high byte of begin {h[i]:6.1f} | unwind middle {u9[i]:6.1f} high {u10[i]:6.1f}")
