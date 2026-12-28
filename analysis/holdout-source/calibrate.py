"""calibrate.py : the equalizer, the cut and the coding filter between HOLDOUT's bytes and its sound, measured on the four noises whose bytes are silence in both channels (space, y, w, T). Writes chain_measured.npz. About 5 minutes."""
from chain import *
v = np.zeros(V)
for g in key: j0 = int(np.round((S[g]+of[g]+B["place"][g]*8.82/24-c0)/8.82)); v[j0:j0+5000] = np.where(B["b"][g] > 128, 127/128, -1.)
def lsq(let, nodes, thr=.88, ridge=1e-7):
    nn = len(nodes); S1 = 0; S2 = 0; N = 50*128; NO = 441*128; kk = np.arange(N//2); q = kk/N; H = np.array([np.interp(q, nodes, np.eye(nn)[j], right=0) for j in range(nn)])
    for c in let:
        g = I[c]; j0 = int(np.ceil((S[g]-c0)/8.82))+3; b = v[j0:j0+4990]; U = np.fft.fft(np.r_[b, np.zeros(N-4990)])[:N//2]*np.exp(-2j*np.pi*kk/NO*(c0+8.82*j0-S[g])); t0, t1 = int(250*8.82), int(4740*8.82); yy = y[S[g]+t0:S[g]+t1]; m = abs(yy) < thr
        X = np.array([np.fft.irfft(np.r_[U*h, np.zeros(NO//2+1-N//2)], NO)[t0:t1][m]*NO/N for h in H]).T; X = np.c_[X, np.ones(len(X))]; ww = min(nc[g], 100); S1 = S1+ww*X.T@X; S2 = S2+ww*X.T@yy[m]
    return np.linalg.solve(S1+np.eye(nn+1)*S1.trace()/nn*ridge, S2)[:-1]
nodes = np.arange(0, .4851, .0025); k = np.interp(nodes, np.arange(0, .4851, .00125), lsq(" ywTI", np.arange(0, .4851, .00125)))
Rn = {c: Run(c) for c in " ywT"}; vl = {c: getv(Rn[c], v) for c in Rn}; ww = {" ": 1., "y": .5, "w": .5, "T": .3}; h = np.zeros(2*LAG+1); h[LAG] = 1; C = .9; k, h, dc, o = calib(vl, Rn, nodes, k, h, C, 3, ww, verbose=False)
for t in range(5):
    for c, r in Rn.items(): vl[c] = solve2(r, vl[c], np.interp(r.q, nodes, k, right=0), h, dc, C, pr(True, True), 3, 80, box=False)
    if t == 1: n2 = np.arange(0, .4851, .00125); k = np.interp(n2, nodes, k); nodes = n2
    k, h, dc, o = calib(vl, Rn, nodes, k, h, C, 2, ww, verbose=False); print("round", t, "miss in thousandths", o, flush=True)
np.savez(OUT+"chain_measured.npz", nodes=nodes, k=k, h=h, dc=dc, C=C); print("gain in dB at Hz:", " ".join("%.0f:%.1f" % (5000*a, 20*np.log10(abs(b)+1e-9)) for a, b in zip(nodes[::10], k[::10])))
