"""The fit of jumps joined by one slope, as in shape.py (test R2)."""
import numpy as np
from scipy.optimize import least_squares
top = 2 * np.pi
def basis(tau, k): return np.exp(-1j * top * np.outer(k, tau)) / (1j * top * k[:, None]) * 2
def ri(z): return np.r_[z.real, z.imag]
def solve(tau, c, k): B = basis(tau, k); M = np.r_[B.real, B.imag]; h = np.linalg.lstsq(M, ri(c), rcond=None)[0]; r = c - B @ h; return h, 1 - (abs(r) ** 2).sum() / (abs(c) ** 2).sum()
def jumps(c, k, Jmax, stop=None):
    g = np.arange(880) / 880; G = basis(g, k); r = c.copy(); tau = np.zeros(0); o = {}
    for J in range(1, Jmax + 1):
        s = abs(np.real(np.conj(G).T @ r)); 
        for t in tau: s[np.abs((g - t + .5) % 1 - .5) < .004] = 0
        tau = np.r_[tau, g[s.argmax()]]
        def f(p): h, e = solve(p, c, k); return ri(c - basis(p, k) @ h)
        tau = least_squares(f, tau, max_nfev=12).x % 1; h, e = solve(tau, c, k); r = c - basis(tau, k) @ h; o[J] = (e, np.sort(tau), h[np.argsort(tau)])
        if stop and e >= stop: break
    return o
