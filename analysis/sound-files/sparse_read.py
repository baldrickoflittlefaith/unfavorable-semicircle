"""Text that is mostly spaces, at 100 bytes a second (FEND, FOND's right side, MAX TEND).
value = base + smear * (byte - 32), where base wanders slowly and smear is the shape one lone byte comes out as (a cut-off
sinc; the letters that open FEND 10, 236 bytes apart, have it). Picks the positions that stand out, solves their sizes together, and re-estimates the base."""
import numpy as np
from scipy.signal import fftconvolve
from scipy.ndimage import median_filter, maximum_filter1d
def shape(fc=.944, K=200):
    """one lone byte as it comes back: a sinc cut off at fc of half the byte rate"""
    k = np.arange(-K, K + 1); return fc * np.sinc(fc * k) * np.kaiser(2 * K + 1, 4.)
def read(v, h, thr=6., rounds=8, width=151):
    K = len(h) // 2; base = median_filter(v, width, mode="reflect"); x = np.zeros(len(v)); sup = np.zeros(len(v), bool)
    for rnd in range(rounds):
        r = v - base - fftconvolve(x, h, "same"); m = np.abs(r); t = max(thr, 40 * .5 ** rnd)
        sup |= (m > t) & (m >= maximum_filter1d(m, 3) - 1e-9)
        for it in range(3):
            # conjugate gradient on the chosen positions
            g = fftconvolve(v - base - fftconvolve(x, h, "same"), h, "same") * sup; p = g.copy(); gg = g @ g
            for k in range(60):
                if gg < 1e-3: break
                q = fftconvolve(fftconvolve(p, h, "same"), h, "same") * sup + 1e-3 * p; al = gg / (p @ q); x += al * p; g -= al * q; g2 = g @ g; p = g + g2 / gg * p; gg = g2
            left = v - fftconvolve(x, h, "same"); base = median_filter(left, width, mode="reflect"); base = fftconvolve(np.pad(base, 15, mode="edge"), np.ones(31) / 31, "valid")
        kill = sup & (np.abs(x) < thr * .6); sup &= ~kill; x[kill] = 0
    r = v - base - fftconvolve(x, h, "same"); return x, base, sup, r
def text(x, sup, spacebyte=32):
    t = np.full(len(x), 32, "u1"); t[sup] = np.clip(np.round(spacebyte + x[sup]), 0, 255); return t.tobytes()
