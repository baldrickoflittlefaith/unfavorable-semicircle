#!/usr/bin/env python3
"""Compare how much high-frequency detail each saved copy of the handshake has. A copy cannot contain detail its source lacks.

    python3 -I analysis/tweets/handshake_quality.py CLEAN.npy-or-video@START@LENGTH video[@channel] ...

The first argument is the reference handshake. For each video: best match (0 to 1), where, and loudness in dB by band, relative to 0-1 kHz.
"""
import subprocess, sys
import numpy as np
def fftconvolve(a, b, _=None):
    n = len(a) + len(b) - 1; m = 1 << n.bit_length()
    return np.fft.irfft(np.fft.rfft(a, m) * np.fft.rfft(b, m), m)[len(b) - 1:len(a)]
R = 44100
def load(p, ch, ss=0, t=None):
    f = {"l": "pan=mono|c0=c0", "r": "pan=mono|c0=c1", "m": "aresample"}[ch]
    c = ["ffmpeg", "-nostdin", "-v", "error", "-ss", str(ss)] + (["-t", str(t)] if t else []) + ["-i", p, "-map", "0:a:0", "-af", f] + (["-ac", "1"] if ch == "m" else []) + ["-ar", str(R), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(c, capture_output=True).stdout, np.float32).astype(float)
def bands(x):
    p = np.abs(np.fft.rfft(x)) ** 2; f = np.fft.rfftfreq(len(x), 1 / R); base = p[f < 1000].sum() + 1e-20
    return " ".join(f"{10 * np.log10(p[(f >= a) & (f < b)].sum() / base + 1e-12):6.1f}" for a, b in [(1000, 2000), (2000, 4000), (4000, 8000), (8000, 12000), (12000, 16000), (16000, 20000)])
p, s, l = sys.argv[1].rsplit("@", 2); ref = load(p, "r", float(s), float(l)); ref -= ref.mean()
print("bands: 1-2 2-4 4-8 8-12 12-16 16-20 kHz\nreference", bands(ref))
for a in sys.argv[2:]:
    p, ch = a.rsplit("@", 1) if a[-2] == "@" else (a, "m")
    x = load(p, ch, 0, 600)
    if len(x) < len(ref): print("no sound", p[-30:]); continue
    c = fftconvolve(x, ref[::-1], "valid"); e = np.maximum(fftconvolve(x * x, np.ones(len(ref)), "valid"), 1e-6)
    r = np.abs(c) / np.sqrt(e * (ref @ ref)); i = int(r.argmax()); print(f"{r[i]:.2f} at {i / R:7.2f}s", bands(x[i:i + len(ref)]), p.split("/")[-1][:40], ch)
