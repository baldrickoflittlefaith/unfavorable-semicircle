"""formats.py LETTERS.npz KEY.npy ADPCM.so [rates and gains are fixed below] : the exact decoders follow the points of each character at 24 places in the step. Miss at the points, in 1/1000 of full height, only where the wave is not cut."""
import sys, ctypes as C, numpy as np
sys.argv, av = sys.argv[:3]+["x"], sys.argv; import importlib; p2 = importlib.import_module("points2"); L = C.CDLL(av[3]); f4 = np.ctypeslib.ndpointer(np.float32, flags="C"); u1 = np.ctypeslib.ndpointer(np.uint8, flags="C"); L.search.argtypes = [C.c_int, f4, f4, C.c_long, C.c_float, C.c_int, C.c_int, C.c_float, u1, f4]
A, key, pad, n, m0 = p2.A, p2.key, p2.pad, p2.n, p2.m0; LV = .945
def curve(g):
    B = p2.basis("sinc", 0.); v, m, _ = p2.fit(B, A[g][pad+m0:pad+n-m0]); return v[p2.H+6:-p2.H-6], m
def shift(x, d): F = np.fft.rfft(x); return np.fft.irfft(F*np.exp(2j*np.pi*np.arange(len(F))/len(x)*d), len(x))
def search(y, kind, gain=1., sig=24., B=100):
    """gain: how many times the decoded wave was raised before it was cut"""
    z = np.ascontiguousarray(np.clip(y, -LV*gain, LV*gain)/LV/gain*2047, "f4"); w = np.where(abs(y) > .93, .05 if gain > 1 else 1., 1.).astype("f4"); o = np.zeros(len(z), "u1"); f = np.zeros(len(z), "f4"); L.search(kind, z, w, len(z), sig, B, 0, 0., o, f); return o, f/2047*LV*gain
def miss(y, f): m = abs(y) < .9; return 1e3*np.sqrt(np.mean((y-f)[m]**2)), 1e3*np.median(abs(y-f)[m])
if __name__ == "__main__":
    for s in " etsa":
        g = [k for k in key if key[k] == s][0]; v, m = curve(g); print("%r joining miss %.4f" % (s, m)); R = []
        for d in range(24):
            y = shift(v, d/24); R.append([d, 100*np.mean(abs(y) > 1.0)]+[miss(q, search(q, k)[1])[0] for q, k in ((y, 0), (y, 1), (y, 2), (y[::-1], 0))])
        R = np.array(R)
        for j, nm in enumerate(("% over full height", "VOX", "IMA", "wrong table", "VOX backwards")): q = R[:, j+1]; print("   %-20s lowest %.1f at %2d/24, middle %.1f" % (nm, q.min(), q.argmin(), np.median(q)), flush=True)
