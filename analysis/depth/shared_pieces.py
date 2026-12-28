"""Looked at afterwards, not a planned check: does the loudest 0.6 s of each sound also occur inside other sounds? python3 -I shared_pieces.py BANK.npz"""
import sys, numpy as np
b = np.load(sys.argv[1])["bank"]; r = 11025; B = np.stack([x[:len(x)//4*4].reshape(-1, 4).mean(1) for x in b])[:, int(.1*r):int(2.2*r)]; S, W = B.shape; N = 1 << 16
f = np.fft.rfftfreq(N, 1/r); B = np.fft.irfft(np.fft.rfft(B, N) * ((f > 250) & (f < 1700)), N)[:, :W]; n = int(.6*r)
E = np.cumsum(np.c_[np.zeros(S), B**2], 1); st = (E[:, n:] - E[:, :-n]).argmax(1); e = np.sqrt(E[:, n:] - E[:, :-n] + 1); FB = np.fft.rfft(B, N)
for back in (False, True):
    M = np.zeros((S, S)); A = np.zeros((S, S))
    for i in range(S):
        t = B[i, st[i]:st[i]+n]; t = t[::-1] if back else t; c = np.fft.irfft(FB * np.conj(np.fft.rfft(t, N)), N)[:, :W-n+1] / (e * np.linalg.norm(t)); q = c.argmax(1); M[i] = c[np.arange(S), q]; A[i] = (st[i] - q) / r
    if not back: np.fill_diagonal(M, 0)
    o = np.dstack(np.unravel_index(np.argsort(-M, axis=None)[:14], M.shape))[0]
    print("backwards" if back else "forwards", "| pairs at 0.95, 0.9, 0.8, 0.7:", [(M >= v).sum() for v in (.95, .9, .8, .7)], "| best:", [(int(i)+1, int(j)+1, round(float(M[i, j]), 2), round(float(A[i, j]), 2)) for i, j in o])
