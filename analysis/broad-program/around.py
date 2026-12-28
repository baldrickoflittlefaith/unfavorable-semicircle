"""around.py BROAD.npy FILE BYTE SECOND BACK FORTH : the file followed along the clock from one known place: likeness of each 64 values, best within 2 values of the place that the time asks for."""
import sys, numpy as np
x = np.load(sys.argv[1], mmap_mode="r"); FS = 44100; R = 4419.19; b = np.fromfile(sys.argv[2], "u1").astype(float); B0 = int(sys.argv[3]); T0 = float(sys.argv[4]); A, Z = int(sys.argv[5]), int(sys.argv[6])
def kern(d): return np.sinc(.955*d)*.955*np.where(abs(d) < 60, np.cos(np.pi*d/120)**2, 0)
def rd(p): s = (T0+p/R)*FS; h = np.floor(s).astype(int); q = s-h; f = lambda k: np.asarray(x[h+k], "f8"); a, c, d, e = f(-1), f(0), f(1), f(2); return ((c+.5*q*(d-a+q*(2*a-5*c+4*d-e+q*(3*(c-d)+e-a))))/16384*128+128).clip(0, 255)
out = []
for a in range(-A, Z, 64):
    y = rd(np.arange(a, a+64.)); r = (-1, 0)
    for d in np.arange(-2, 2.01, .25):
        q = np.arange(a-60, a+124); m = (kern((np.arange(a, a+64.)+d)[:, None]-q[None])@b[np.clip(q+B0, 0, len(b)-1)]).clip(0, 255); c = np.corrcoef(m, y)[0, 1] if m.std() > 1 and y.std() > 1 else np.nan; r = max(r, (np.nan_to_num(c, nan=-1), d))
    out.append((a, *r, y.std()))
print(" ".join("%d:%.2f@%.2f" % r[:3] for r in out))
