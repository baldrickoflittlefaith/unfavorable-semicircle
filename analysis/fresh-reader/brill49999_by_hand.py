#!/usr/bin/env python3
"""The main results of the page on BRILL 49999, repeated from the words of the page of 25 December 2026 (morning) alone,
before any of the project's scripts was opened. Usage: python -B brill49999_by_hand.py TEMPFOLDER"""
import subprocess, sys, glob, re
from pathlib import Path
import numpy as np
from scipy import signal
R = Path(__file__).resolve().parents[2]; T = Path(sys.argv[1]); T.mkdir(exist_ok=True)
V = glob.glob(str(R/"one-offs/second-channel/*BRILL 49999-D9X9r2QYFlc.webm"))[0]
C = glob.glob(str(R/"archive-org/first-channel-clips/original/*150399-*.mp4"))[0]
P = R/"sources/community-wiki/docs/june_22_brill_composite.jpg"
def run(*a): subprocess.run(["nice", "ffmpeg", "-nostdin", "-v", "error", "-y", *map(str, a)], stdin=subprocess.DEVNULL, check=True)
def corr(a, b):
    a = a-a.mean(); b = b-b.mean(); return float(a@b/np.sqrt((a@a)*(b@b)+1e-30))

print("== picture")
if not (T/"f.rgb").exists(): run("-i", V, "-an", "-vf", "scale=1:1:flags=area", "-pix_fmt", "rgb24", "-f", "rawvideo", T/"f.rgb")
if not (T/"p.rgb").exists(): run("-i", P, "-pix_fmt", "rgb24", "-f", "rawvideo", T/"p.rgb")
f = np.fromfile(T/"f.rgb", np.uint8).reshape(-1, 3).mean(1); p = np.fromfile(T/"p.rgb", np.uint8).reshape(-1, 3).mean(1)
print("frames", len(f), "picture pixels", len(p))
k = np.arange(len(f))
for v in (37.9, 37.98, 38, 38.02, 38.1, 45, 60):
    n = np.floor(k*v/30+1e-9).astype(int); ok = n < len(p); print(f"  {v:6} pixels a second: {corr(f[ok], p[n[ok]]):.3f}")

print("== sound")
if not (T/"s.raw").exists(): run("-i", V, "-vn", "-f", "s16le", T/"s.raw")
s = np.memmap(T/"s.raw", np.int16, "r").reshape(-1, 2); sr = 44100
print("seconds", len(s)/sr)
print("== block grid: size of the third difference, folded at a period; largest place against the median")
def fold(ch, per, bins=2000):
    tot = np.zeros(bins); cnt = np.zeros(bins)
    for a in range(0, len(s)-4, 10*sr):
        x = s[a:a+10*sr+3, ch].astype(np.float32); d = np.abs(np.diff(x, 3)); d = np.minimum(d/(np.median(d)+1), 30)
        b = ((np.arange(a, a+len(d))/sr % per)/per*bins).astype(int); tot += np.bincount(b, d, bins); cnt += np.bincount(b, minlength=bins)
    m = tot/np.maximum(cnt, 1); return m
for ch in (0, 1):
    for per in (0.78332, 0.77, 0.79, 0.7820, 0.7846, 0.80):
        m = fold(ch, per); i = m.argmax(); z = (m.max()-np.median(m))/m.std()
        print(f"  {'left right'.split()[ch]:5} {per:.5f} s: peak {m.max()/np.median(m):.2f} times the median ({z:.0f} sd) at {i/2000*per:.4f} s")
print("== the voice, right side, 1:41 to 1:50, against the places 675 and 1143 blocks later, 300 to 5000 Hz")
sos = signal.butter(4, (300, 5000), "band", fs=sr, output="sos")
def piece(t0, t1, ch): a = int(round(t0*sr)); return signal.sosfiltfilt(sos, s[a:a+int(round((t1-t0)*sr)), ch].astype(float))
for ch in (0, 1):
    for nb in (675, 1143, 674, 676, 800):
        x = piece(101, 110, ch); y = piece(101+nb*.78332-.05, 110+nb*.78332+.05, ch)
        c = signal.correlate(y, x, "valid", "fft"); e = np.sqrt(np.convolve(y*y, np.ones(len(x)), "valid")*(x@x)) if False else np.sqrt((x@x)*(y@y))
        j = np.abs(c).argmax(); q = y[j:j+len(x)]
        print(f"  {'left right'.split()[ch]:5} {nb:5} blocks: best likeness {corr(x, q):+.3f} at {nb*.78332*1000-50+j/sr*1000:.2f} ms ({(nb*.78332-.05+j/sr)/nb:.6f} s a block)")
print("== a turned passage, right side: 7:01 to 7:19 and 12:08 to 12:26, mirror 583.50")
x = piece(421, 439, 1)[::-1]; m = 583.5; y = piece(2*m-439-.1, 2*m-421+.1, 1)
c = signal.correlate(y, x, "valid", "fft"); j = np.abs(c).argmax(); print(f"  likeness {corr(x, y[j:j+len(x)]):+.3f}, mirror at {m-.05+j/sr/2:.4f} s; same passage not turned {max(abs(signal.correlate(y,x[::-1],'valid','fft')))/np.sqrt((x@x)*(y@y)):.3f}")
print("== the file of 150399: one byte a sample at 44,100 a second in the clip, 2,400 a second here")
run("-i", C, "-f", "s16le", T/"c.raw"); c = np.fromfile(T/"c.raw", np.int16)
def alaw(b):
    b = b ^ 0x55; sg = b & 0x80; e = (b >> 4) & 7; m = b & 15; v = np.where(e == 0, (m << 4)+8, ((m << 4)+0x108) << np.maximum(e-1, 0)); return np.where(sg, v, -v)
def mulaw(b):
    b = ~b & 255; e = (b >> 4) & 7; m = b & 15; v = (((m << 3)+0x84) << e)-0x84; return np.where(b & 0x80, -v, v)
B = np.arange(256)
for name, tab in (("A-law", alaw(B)), ("mu-law", mulaw(B)), ("plain", (B-128)*256)):
    o = np.argsort(tab); pos = np.searchsorted(tab[o], c); pos = np.clip(pos, 1, 255)
    lo, hi = tab[o][pos-1], tab[o][pos]; by = np.where(c-lo < hi-c, o[pos-1], o[pos]).astype(float)
    n = 4800; out = []
    for ch in (0, 1):
        z = signal.resample_poly(np.asarray(s[:125*sr, ch], float), 8, 147)   # 44,100 -> 2,400
        hits = []
        for i in range(0, len(by)-n, n):
            u = by[i:i+n]-by[i:i+n].mean(); q = signal.correlate(z, u, "valid", "fft")
            cs = np.cumsum(np.r_[0, z]); cq = np.cumsum(np.r_[0, z*z]); v = cq[n:]-cq[:-n]-(cs[n:]-cs[:-n])**2/n
            r = q/np.sqrt(np.maximum(v, 1)*(u@u)); j = np.abs(r).argmax(); hits.append((i, j, r[j]))
        h = np.array(hits); d = h[:, 1]-h[:, 0]; best = max(np.sum(np.abs(d-x) < 60) for x in d); x = [x for x in d if np.sum(np.abs(d-x) < 60) == best][0]
        on = np.abs(d-x) < 60; print(f"  {name:7} {'left right'.split()[ch]:5}: {best} of {len(h)} blocks on one line, start {x/2400:.3f} s, median likeness on the line {np.median(h[on, 2]):+.3f}")
print("== the table of 68, right side, 1:52 to 2:10: height by place in the row")
z = signal.resample_poly(np.asarray(s[112*sr:130*sr, 1], float), 8, 147)
for w in (67, 68, 69, 28, 70):
    r = z[:len(z)//w*w].reshape(-1, w); print(f"  rows of {w}: share of the spread explained by the place {r.mean(0).var()/z.var():.3f}; row with next row {corr(r[1:].ravel(), r[:-1].ravel()):.3f}")
