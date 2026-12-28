"""coordinator_check.py : written apart from the other scripts. Two predictions for the right side of LOCK beneath the voice, tested on the pauses only.
A (row of waves): one tone of fixed period keeps its place through all four pauses, at 825.9 samples, although the pulses come at unequal distances.
B (even beat): the loudness of the pulses keeps its place at a beat of 11,811 to 11,821 samples better than at the old loop's third, 11,838.7.
C (old loop): the wave form repeats after 35,516 samples; compared with the sum of whole waves next to it, 43 x 825.9 = 35,514."""
import sys, os, numpy as np
os.environ.setdefault("LUS_WORK", ".")
sys.path.insert(0, "analysis/lock-under-speed")
from common import LOCK, PAUSES, SR, dec
from scipy.signal import butter, sosfiltfilt
x = dec(LOCK, 2, 0, 62)[:, 1]
t = np.concatenate([np.arange(p, q) for p, q in PAUSES]).astype(float); seg = np.concatenate([np.full(q-p, i) for i, (p, q) in enumerate(PAUSES)])
y = sosfiltfilt(butter(3, [40, 75], btype="band", fs=SR, output="sos"), x)[t.astype(int)]
def coh(T, s=slice(None)):   # share of the band's power explained by one tone of period T with one phase in all pauses
    w = 2*np.pi*t[s]/T; A = np.c_[np.cos(w), np.sin(w)]; c, *_ = np.linalg.lstsq(A, y[s], rcond=None); return 1-((y[s]-A@c)**2).sum()/(y[s]**2).sum()
k = slice(None, None, 16); Ts = np.arange(700, 960, .05); v = np.array([coh(T, k) for T in Ts]); o = np.argsort(-v)
print("A one tone through all pauses: best period %.2f samples (%.2f Hz), explains %.3f; at 825.9: %.3f" % (Ts[o[0]], SR/Ts[o[0]], v.max(), coh(825.9, k)))
print("  five best separate periods:", [(round(float(Ts[i]), 2), round(float(v[i]), 3)) for i in range(1, len(v)-1) if v[i] > v[i-1] and v[i] > v[i+1] and v[i] > .6*v.max()][:12])
# the phase, fitted in each pause alone at 825.9
for T in (825.9,):
    for i in range(4):
        m = seg == i; w = 2*np.pi*t[m]/T; c, *_ = np.linalg.lstsq(np.c_[np.cos(w), np.sin(w)], y[m], rcond=None); print("  pause", i+1, "phase in waves: %.3f" % (np.arctan2(c[1], c[0])/2/np.pi))
e = sosfiltfilt(butter(2, 12, fs=SR, output="sos"), sosfiltfilt(butter(3, [20, 330], btype="band", fs=SR, output="sos"), x)**2)[t.astype(int)]
def beat(T):
    w = 2*np.pi*t[k]/T; A = np.c_[np.ones(len(w)), np.cos(w), np.sin(w), np.cos(2*w), np.sin(2*w)]; z = e[k]; c, *_ = np.linalg.lstsq(A, z, rcond=None); return 1-((z-A@c)**2).sum()/((z-z.mean())**2).sum()
Bs = np.arange(11000, 12700, 1.); b = np.array([beat(T) for T in Bs]); i = b.argmax(); print("B even beat: best %.0f samples, explains %.3f; 11,815.4: %.3f; 11,838.7: %.3f; within 0.005 of the best from %.0f to %.0f" % (Bs[i], b[i], beat(11815.4), beat(11838.7), Bs[b > b[i]-.005].min(), Bs[b > b[i]-.005].max()))
