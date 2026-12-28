"""joins.py PIECE SOUND ... : joins every PIECE samples, by time. The fast changes of the wave (third difference, evened) and the loudness of 1,600 to 6,000 Hz, folded at PIECE on one clock. For 0-95 s and 100-202 s: agreement of the 4 quarters of the part; the same for 400 other lengths; depth of the fold in dB."""
import sys, numpy as np; from snd import *; from scipy.signal import butter, sosfiltfilt; from scipy.ndimage import uniform_filter1d as uf
def curves(x, h=16):
    o = {}; d = np.abs(np.diff(x, 3, append=[0, 0, 0])); d = d/(uf(d, 2001)+1e-7); m = len(x)//h; o["fast"] = np.log(np.minimum(d, 8)[:m*h].reshape(m, h).mean(1)+.05)
    for lo, hi in ((100, 700), (900, 2200), (1600, 6000)): e = sosfiltfilt(butter(3, [lo, hi], "band", fs=SR, output="sos"), x)**2; v = np.log(e[:m*h].reshape(m, h).mean(1)+1e-3*e.mean()+1e-15); v -= uf(v, 413); s = 1.48*np.median(np.abs(v)); o["%d-%d" % (lo, hi)] = np.clip(v, -4*s, 4*s)
    return o
def prof(v, P, s0, s1, h=16, n=48, parts=4):
    i = np.arange(s0, s1); b = (((i+.5)*h/P) % 1*n).astype(int); q = np.minimum((i-s0)*parts//(s1-s0), parts-1); z = np.bincount(q*n+b, v[s0:s1], parts*n)/np.maximum(np.bincount(q*n+b, minlength=parts*n), 1); z = z.reshape(parts, n); return z-z.mean(1, keepdims=True)
def agree(z): z = z/(np.linalg.norm(z, axis=1, keepdims=True)+1e-12); g = z@z.T; return g[np.triu_indices(len(z), 1)].mean()
if __name__ == "__main__":
    P = float(sys.argv[1]); rng = np.random.default_rng(1); O = rng.uniform(1600, 2150, 400); O = O[(np.abs(O-P) > 4)]
    for f in sys.argv[2:]:
        x = np.load(f).astype(float) if f.endswith("npy") else read(f); print(f.split("/")[-1][:40])
        for nm, v in curves(x).items():
            s = "  %-10s" % nm; ref = None
            for a, b in ((0, 202), (2, 95), (100, 202), (2, 48), (48, 95), (100, 150), (150, 202)):
                i, j = int(a*SR/16), int(b*SR/16); j = min(j, len(v)); z = prof(v, P, i, j); w = np.array([agree(prof(v, q, i, j)) for q in O]) if b-a > 60 else None; s += " | %d-%d s: %.2f" % (a, b, agree(z))+(" (others middle %.2f, top %.2f; swing %.2f dB)" % (np.median(w), w.max(), 4.343*np.ptp(z.mean(0))) if w is not None else "")
            u, w = prof(v, P, int(2*SR/16), int(95*SR/16)).mean(0), prof(v, P, int(100*SR/16), int(202*SR/16)).mean(0); print(s+" | the two halves' folds agree %.2f" % np.corrcoef(u, w)[0, 1], flush=True)
