"""rowcomb.py DIR NAME...: row length of DIR/NAME.groups.npy (from slim4.py) by a comb over all multiples."""
import sys, numpy as np, scipy.fft as sf
def comb(H):
    H = H-H.mean(0); n = len(H); F = sf.rfft(H, 2*n, axis=0); c = sf.irfft((np.abs(F)**2).sum(1))[:n]; c = c/c[0]*n/(n-np.arange(n)); top = int(n*.8); W = np.arange(100, 6001); s = np.zeros(len(W))
    for i, w in enumerate(W): k = np.arange(1, top//w); s[i] = c[k*w].mean()-.5*(c[k*w-w//2].mean()+c[k*w+w//2].mean()) if len(k) > 2 else 0
    return W, s
def top(W, s, k=6):
    o = [];  s = s.copy()
    for _ in range(k): i = s.argmax(); o.append((int(W[i]), round(float(s[i]), 3))); s[max(0, i-15):i+16] = -9
    return o
for nm in sys.argv[2:]:
    G = np.load(f"{sys.argv[1]}/{nm}.groups.npy").astype("f8"); n = len(G); g = np.random.default_rng(1); H = G[:n//64*64].reshape(-1, 64, 4); H = H[g.permutation(len(H))].reshape(-1, 4)
    for t, q in (("whole", G), ("first half", G[:n//2]), ("second half", G[n//2:]), ("luck", H)): print(nm, t, top(*comb(q)), flush=True)
