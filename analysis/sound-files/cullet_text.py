"""cullet_text.py VALUES.npy rgbline.so OUT.txt CULLET.rgb: characters of CULLET's sound.
YouTube's copy lost the fastest wiggle (up, down, up, down on neighbouring characters), so "98,36,66" can look like "89,46,57". The line ends and
commas have known values, so they show how much of that wiggle is missing at each place; it is put back, the most likely "r,g,b" lines are read, the leak
between neighbours is fitted (241 taps), and so on. The video's own colours are only used at the end, to check."""
import sys, ctypes, numpy as np
from scipy.signal import fftconvolve
v = np.load(sys.argv[1]).astype("f8"); L = ctypes.CDLL(sys.argv[2]); a = np.nonzero(v < 100)[0][[0, -1]]; v = v[a[0]:a[1]+1]; n = len(v); alt = 1-2.*(np.arange(n) & 1)
def dec(x):
    x = x.astype("f4"); o = np.zeros(n, "u1"); c = ctypes.c_double(0)
    L.decode(x.ctypes.data_as(ctypes.c_void_p), n, None, o.ctypes.data_as(ctypes.c_void_p), ctypes.byref(c)); return o, c.value
def wiggle(x, b, sd=14.):
    p = np.isin(b, (13, 10, 44)); g = np.exp(-.5*(np.arange(-80, 81)/sd)**2); e = np.where(p, x-b, 0); e = np.where(abs(e) < 4, e, 0)*alt
    return fftconvolve(e, g, "same")/(fftconvolve(p.astype("f8"), g, "same")+.3)*alt
R = np.fromfile(sys.argv[4], "u1").reshape(-1, 3).astype(int)
def check(b):
    ln = bytes(b).decode().split("\r\n"); Q = np.array([[int(q) for q in s.split(",")] if s.count(",") == 2 and s[-1] != "," else [-99]*3 for s in ln])
    m = min(len(Q), len(R)); e = abs(Q[:m]-R[:m]).max(1); return ln, Q, "lines %d, all three colours within 3 of the video %.4f, within 6 %.4f" % (len(Q), (e <= 3).mean(), (e <= 6).mean())
b, c = dec(v); print("plain:", check(b)[2])
x = v
for it in range(4): b, c = dec(v-wiggle(v, b)); print("line ends used, pass", it+1, check(b)[2], flush=True)
K = 120
for it in range(5):
    f0 = b.astype("f8")-b.mean(); s = slice(200000, 700000); A = np.stack([f0[s.start+j:s.stop+j] for j in range(-K, K+1)], 1); y = v[s]-b.mean()
    h = np.linalg.solve(A.T@A+1*np.eye(2*K+1), A.T@y); h = (h+h[::-1])/2; r = v-b.mean()-fftconvolve(f0, h, "same")
    x = b+r; x = x-wiggle(x, b, 25.)*.5; b2, c = dec(x); ch = (b2 != b).mean(); b = b2
    print("leak fitted, pass", it+1, "h0 %.3f, noise %.3f, changed %.5f;" % (h[K], r.std(), ch), check(b)[2], flush=True)
    if ch < 1e-6: break
open(sys.argv[3], "wb").write(bytes(b)); ln, Q, _ = check(b); print("first", ln[:4], "last", ln[-4:])
