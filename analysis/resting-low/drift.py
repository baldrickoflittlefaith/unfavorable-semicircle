"""drift.py : the rate of a grid of bytes, from the drift of the best start. Run: PYTHON -B drift.py NAME START RATE [RATE ...] (NAME may be OURS-noise, or a .npy of a wave in bytes)"""
import sys; from floor import *
def drift(x, R, t0=.2, J=60, n=60, starts=6):
    """The best start moves by g of a value from piece to piece; the true rate is R n/(n - g)."""
    p = np.arange(starts)/starts; E = scan(x, R, t0, J, n, starts); ok = E.max(1) > .3; c = -(E*np.exp(-2j*np.pi*p)).sum(1)/np.maximum(E.sum(1), 1e-9)*ok; w = np.abs(c)+1e-12; top = 2*np.median(w[ok])
    u = c/w*np.minimum(w, top); u = u/np.abs(u).sum(); g = np.arange(-.5, .5, .06/J); z = np.abs(np.exp(2j*np.pi*np.outer(g, np.arange(J)))@u); i = z.argmax(); far = np.abs((g-g[i]+.5) % 1-.5) > 2.5/J; m = E[ok]
    return R*n/(n+g[i]), z[i], z[far].max(), np.median(m.min(1)), np.median(m.max(1)/np.maximum(m.min(1), .01))
def noise(R, sec, seed=1):
    """OURS, no original: smooth noise below 0.4773 R, moved down and cut off at the floor, with 1 step of rough noise."""
    from scipy.signal import firwin, fftconvolve
    r = np.random.default_rng(seed); y = fftconvolve(r.standard_normal(int(sec*FS)), firwin(int(FS/R*60) | 1, .4773*R, fs=FS), "same"); y = 20+60*y/y.std(); return np.clip(y, 0, 255)+r.standard_normal(len(y))*.7
if __name__ == "__main__":
    nm, t = sys.argv[1], float(sys.argv[2])
    for R in map(float, sys.argv[3:]):
        J = int(os.environ.get('PIECES', 60)); d = J*60/R*1.03+1; x = np.load(nm)[int(t*FS):int((t+d)*FS)] if nm.endswith("npy") else noise(R, d) if nm == "OURS-noise" else read(nm, t, d)*128+128
        a, z, o, m, q = drift(x, R, J=J); print("%-10s %6.0f s assumed %8.2f: rate %9.3f strength %.2f (next %.2f)  misfit %.2f, worst/best %.2f" % (nm.split("/")[-1], t, R, a, z, o, m, q), flush=True)
