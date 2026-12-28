"""rules.py: the measures and marks of CHECKS.txt, for the output of frames.py. Used by judge.py, control.py and moth.py."""
import numpy as np

def steps(m): return np.abs(np.diff(m[:, :3], axis=0)).sum(1)

def rhythm(m):
    """strongest frequency of the held frames (repeats a frame, 0 to 0.5), power against the mean, share held"""
    h = (steps(m) < .25).astype(np.float32); share = h.mean()
    if share in (0, 1) or len(h) < 200: return np.nan, 0., share
    p = np.abs(np.fft.rfft(h - share)) ** 2; p[0] = 0; i = int(p[2:].argmax()) + 2
    return i / len(h), float(p[i] / p[1:].mean()), share

def phase(m, block=6000):
    """place (0 to 5, of the later frame) that wins in each block, by share of whole-frame repeats, else by smallest step; and which measure was used"""
    s = np.minimum(steps(m), 3); e = m[1:, 3]; k = np.arange(1, len(m)) % 6; use = e.mean() > .02; win = []
    block = min(block, max(120, len(s) // 8 // 6 * 6))
    for a in range(0, len(s) - block + 1, block):
        c = slice(a, a + block); v = np.array([(-e if use else s)[c][k[c] == i].mean() for i in range(6)])
        if s[c].max() < .25 and not e[c].any(): continue
        if np.ptp(v) == 0: continue
        win.append(int(v.argmin()))
    return np.array(win), "equal frames" if use else "smallest step"

def groups(m, place):
    """groups of six in which the repeat is the fourth"""
    a = (place - 3) % 6; return m[a:a + (len(m) - a) // 6 * 6, :3].reshape(-1, 6, 3)

def back_to_first(m, place):
    g = groups(m, place); g = g[np.abs(np.diff(g, axis=1)).sum((1, 2)) > 1]
    if len(g) < 30: return np.nan
    d = lambda a, b: np.linalg.norm(g[:, a - 1] - g[:, b - 1], axis=1).mean()
    return d(1, 6) / np.mean([d(1, 3), d(1, 4), d(2, 5), d(3, 6), d(4, 6)])

def dots(m, at):
    """for a mask of frames from 1: number of pairs with dots in both, median overlap, share of whole-frame repeats"""
    r = m[1:][at]; ok = (r[:, 4] > 0) & (r[:, 6] > 0) & (m[:-1][at][:, 4] > 0); j = r[ok, 5] / r[ok, 6]
    return int(ok.sum()), float(np.median(j)) if len(j) else np.nan, float(r[:, 3].mean()) if len(r) else np.nan
