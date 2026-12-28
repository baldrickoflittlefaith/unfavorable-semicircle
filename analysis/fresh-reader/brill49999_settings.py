#!/usr/bin/env python3
"""The same results with the settings that the page now states (first pixel, running mean, exact block, start of the grid). Run brill49999_by_hand.py first.
Usage: python -B brill49999_settings.py TEMPFOLDER"""
import sys, re, numpy as np
from pathlib import Path
from scipy import signal
T = Path(sys.argv[1]); s = np.memmap(T/"s.raw", np.int16, "r").reshape(-1, 2); sr = 44100; B, P0 = .78331644, .71512
src = Path(__file__).with_name("brill49999_by_hand.py").read_text(); ns = {"np": np}; exec(src[src.index("def alaw"):src.index("B = np.arange(256)")], ns)
def corr(a, b): a = a-a.mean(); b = b-b.mean(); return float(a@b/np.sqrt((a@a)*(b@b)))
f = np.fromfile(T/"f.rgb", np.uint8).reshape(-1, 3).mean(1); p = np.fromfile(T/"p.rgb", np.uint8).reshape(-1, 3).mean(1); k = np.arange(len(f))
for v in (37.98, 38, 38.02): n = np.floor(k*v/30+.35).astype(int); ok = n < len(p); print(f"picture, {v} pixels a second, start 0.35: {corr(f[ok], p[n[ok]]):.3f}")
print("grid: the 132 strongest clicks of the second half of the sound (third difference over its median in 0.1 s, 50 ms apart) within 1 ms of the grid")
for ch in (0, 1):
    d = []
    for a in range(int(662*sr), int(1323*sr), sr*10):
        x = np.abs(np.diff(s[a:a+sr*10+3, ch].astype(np.float32), 3)); x = x[:len(x)//4410*4410].reshape(-1, 4410); d.append((x/(np.median(x, 1)[:, None]+3)).ravel())
    d = np.concatenate(d); t = []
    for i in np.argsort(-d)[:20000]:
        if all(abs(i-j) > 2205 for j in t): t.append(i)
        if len(t) == 132: break
    t = 662+(np.array(t)+1.5)/sr; g = lambda o: int(np.sum(np.abs((t-P0-o)/B-np.round((t-P0-o)/B))*B < .001))
    print(f"   {['left', 'right'][ch]}: {g(0)} of 132; at 200 other positions at most {max(g(o) for o in np.linspace(.01, B-.01, 200))}")
c = np.fromfile(T/"c.raw", np.int16); box = np.ones(201)/201; hp = lambda x: x-np.convolve(x, box, "same")
def scan(by, z, n=4800):
    z = hp(z); by = hp(by); h = []
    cs = np.cumsum(np.r_[0, z*z])
    for i in range(0, len(by)-n, n):
        u = by[i:i+n]; r = signal.correlate(z, u, "valid", "fft")/np.sqrt((cs[n:]-cs[:-n]+1)*(u@u)); j = r.argmax(); h.append((i, j, r[j]))
    h = np.array(h); d = h[:, 1]-h[:, 0]; x = max(d, key=lambda q: np.sum(np.abs(d-q) <= 3)); on = np.abs(d-x) <= 3; return h, on, x
z = signal.resample_poly(np.asarray(s[:150*sr, 1], float), 8, 147); N = np.arange(256)
print("first file: blocks of 4,800 bytes on one line within 3 bytes, right side, running mean of 201 taken off")
for name, tab in (("A-law", ns["alaw"](N)), ("mu-law", ns["mulaw"](N))):
    o = np.argsort(tab); q = np.clip(np.searchsorted(tab[o], c), 1, 255); lo, hi = tab[o][q-1], tab[o][q]; by = np.where(c-lo < hi-c, o[q-1], o[q]).astype(float)
    h, on, x = scan(by, z); print(f"   {name}: {on.sum()} of {len(h)}, byte 0 of the clip at {x/2400:.3f} s; backwards {scan(by[::-1].copy(), z)[1].sum()}")
    if name == "A-law": np.savetxt(T/"line.txt", np.c_[h, on])
h, on, x = scan(c.astype(float), z); print(f"   the heights of the clip themselves: {on.sum()} of {len(h)}")
