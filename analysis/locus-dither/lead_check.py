"""Third check, written apart from the others: Audacity's shaped dither (published formula, Windows rand()) from the state 1479098033 at value 0 of the WAV file, against the public videos.
Unlike check.py it compares the whole sound, places it by cross-correlation, and lets the right start compete with 60 others: the 20 numbers on either side and 20 far away.   python lead_check.py libcef.dll FOLDER"""
import sys, glob, subprocess, numpy as np
from scipy.signal import resample_poly, correlate, butter, sosfiltfilt
S0, OFF, BL = 1479098033, 18296400, 220500
PL = {3: 1810548, 13: 42294341, 4: 47011237, 9: 56445030}
lib = np.memmap(sys.argv[1], "u1", "r"); M = 2**32
def jump(s, n):  # n steps of the generator by powers of its matrix
    a, c = 214013, 2531011; n %= 2**32
    while n:
        if n & 1: s = (a * s + c) % M
        c = (a * c + c) % M; a = a * a % M; n >>= 1
    return s
def export(first, n, seed):  # values first..first+n of the WAV; the filter is emptied at each block
    b0 = first // BL * BL; out = np.zeros(first + n - b0, int); h = []; s = jump(seed, 2 * b0); f = np.float32; T = list(map(f, (2.033, -2.165, 1.959, -1.590, .6149)))
    src = (lib[b0 - OFF:first + n - OFF].astype(int) - 128) * 256
    for i, v in enumerate(src.tolist()):
        if i % BL == 0: h = [f(0)] * 5
        s = (s * 214013 + 2531011) % M; r1 = (s >> 16) & 32767; s = (s * 214013 + 2531011) % M; r2 = (s >> 16) & 32767
        x = f(v)
        for t, e in zip(T, h): x += t * e
        o = int(np.rint(x + (f(r1) / f(32767) - f(.5) + f(r2) / f(32767) - f(.5)))); h = [x - f(o)] + h[:4]; out[i] = o
    return np.clip(out[first - b0:], -32768, 32767)
def g711(b):  # A-law byte to height, by the standard's table rule
    b = b ^ 0x55; e = (b >> 4) & 7; m = (b & 15) * 16 + 8; m = np.where(e > 0, (m + 256) << np.maximum(e - 1, 0), m); return np.where(b & 128, m, -m) / 32768
sos = butter(4, [15, 150], "band", fs=5760, output="sos")
def wave(v): v = v & 0xffff; h = np.empty(2 * len(v)); h[::2] = g711(v & 255); h[1::2] = g711(v >> 8); return sosfiltfilt(sos, resample_poly(h, 16, 1))
def best(w, y):  # normalised likeness at the best place
    c = correlate(y, w, "valid", "fft"); e = np.convolve(y * y, np.ones(len(w)), "valid") if len(y) < 4e4 else np.maximum(np.cumsum(np.r_[0, y * y])[len(w):] - np.cumsum(np.r_[0, y * y])[:-len(w)], 1e-9)
    q = c / np.sqrt(e * (w @ w)); return float(q.max()), int(q.argmax())
rng = np.random.default_rng(1)
for N, t in ((3, 9000), (13, 700), (4, 15000), (9, 3000)):
    f = [g for g in glob.glob(sys.argv[2] + "/*") if f"LOCUS {N}-" in g][0]
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-t", "20", "-i", f, "-map", "0:a:0", "-af", "pan=mono|c0=c0", "-ar", "5760", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float); y = sosfiltfilt(sos, y)
    first = OFF + PL[N] + int((t + 5) * 180); first = max(first, (first // BL) * BL); n = 1500
    plain = (lib[first - OFF:first - OFF + n].astype(int) - 128) * 256; p, _ = best(wave(plain), y); r, at = best(wave(export(first, n, S0)), y)
    if N in (3, 13): others = [S0 + k for k in range(-20, 21) if k] + rng.integers(1, 2**31, 20).tolist()
    else: others = [S0 - 1, S0 + 1] + rng.integers(1, 2**31, 6).tolist()
    # other starts: only this block's part matters, so the value is jumped to just the same
    o = [best(wave(export(first, n, s)), y)[0] for s in others]
    print(f"LOCUS {N}, second {t}: no noise {p:.4f} | start {S0}: {r:.4f}, {at / 5760:.3f} s into the excerpt | {len(o)} other starts: best {max(o):.4f}", flush=True)
