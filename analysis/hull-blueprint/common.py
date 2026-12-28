"""common.py : the sound read at one height a value, and correlation against files on the graphics card. HULL = path of hull.npy (int16, half volume)."""
import sys, os, numpy as np, torch
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hull-broad-bytes"))
from solver import *
R = 1829.725; PARTS = ((.80, 12.10, 1.), (12.13, 15.90, 1.8), (15.90, 20.33, 2.85))
def read(x, a, b, q=0., gain=1.):
    """heights in bytes at one value each from second a; q: part of a value. The gain is about the middle (128), as gain.py of hull-broad-bytes found"""
    z = cuts(x, [a+q/R], R, int((b-a)*R)-1, 1)[0].clamp(0, 255); return z
def model(T, g=1.):
    """rows of bytes -> the height each would have at the ticks, after the filter, the loudness and the cut-off"""
    n = T.shape[1]; pos = torch.arange(n, device=dev, dtype=torch.float32); K = kern(pos[:, None]-pos[None], .955, 60); return torch.clamp((T.float()@K.T-128)*g+128, 0, 255)
def ncc(W, b):
    """W: windows x n; b: bytes tensor -> best likeness and place of each window over the file (by Fourier)"""
    n = W.shape[1]; N = len(b)
    if N <= n: return None
    L = 1 << int(np.ceil(np.log2(N+n))); w = W-W.mean(1, keepdim=True); w = w/w.norm(dim=1, keepdim=True).clamp(min=1e-3)
    B = torch.fft.rfft(b, L); o1 = torch.zeros(1, device=dev, dtype=torch.float64)
    s = torch.cumsum(torch.cat([o1, b.double()]), 0); s2 = torch.cumsum(torch.cat([o1, b.double()**2]), 0); v = ((s2[n:]-s2[:-n])-(s[n:]-s[:-n])**2/n).clamp(min=n*25.).sqrt().float(); M = []; P = []
    for q in w.split(max(1, (1 << 27)//L)):
        m, p = (torch.fft.irfft(B[None]*torch.fft.rfft(q, L).conj(), L)[:, :N-n+1]/v[None]).max(1); M.append(m); P.append(p)
    return torch.cat(M), torch.cat(P)
