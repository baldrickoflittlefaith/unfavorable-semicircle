"""LOCK's left and right channel measured once more, with code of its own (24 December 2026). Run from the project's top folder:
  ffmpeg -i one-offs/first-channel/*LOCK-P5* -map 0:a -f f32le LOCK.f32
  nice python3 -B analysis/lock-page/places.py LOCK.f32 Hearthstone.exe DOOM3.exe > analysis/lock-page/places.txt
The programs are build 9166 (analysis/lock-ico/sources.txt) and version 1.3.1 (analysis/lock-icons/sources.txt). They are read, never run.
1. 40 pieces of 4 s of the left channel, every 40 s from 50 s on (times fixed before the first run), are each compared with EVERY place of each program, reversed and not reversed.
   A slow change is taken off both (each value less the average of the nine around it). Likeness: correlation, 1 identical, 0 unrelated.
   The place where a piece should lie is calculated from one number per program, taken from the older work: byte 11,236,451 at 0:00 and 32 samples a byte; last byte of DOOM3.exe at 2.64 s and 32.697826 samples a byte.
2. The distance between repeats in the right channel, from blocks up to 40 repeats apart."""
import sys, numpy as np
from scipy.fft import rfft, irfft
R = 48000; S = np.memmap(sys.argv[1], "<f4", "r").reshape(-1, 2); T = np.arange(50, 1650, 40)
less = lambda v: v - np.convolve(v, np.ones(9) / 9, "same")
def values(start, step, count):
    b = int(start) - 1; v = np.asarray(S[b:b + int(count * step) + 4, 0], float); c = np.r_[0, np.cumsum(v)]; e = start - b + np.arange(count + 1) * step
    return np.diff(np.interp(e, np.arange(len(c)), c)) / step
def search(name, path, step, place):
    B = less(np.fromfile(path, np.uint8).astype(np.float32)).astype(np.float32); n = len(B); size = 2 ** int(np.ceil(np.log2(n + 8000))); F = rfft(B, size); hit = 0; rev = 0
    print(name, n, "bytes")
    for t in T:
        m = int(4 * R / step); q = less(values(t * R, step, m)); q -= q.mean(); q /= np.sqrt((q ** 2).sum()); c = np.r_[0, np.cumsum(B, dtype=float)]; d = np.r_[0, np.cumsum(B.astype(float) ** 2)]
        va = d[m:] - d[:-m] - (c[m:] - c[:-m]) ** 2 / m; out = {}
        for way, p in (("reversed", q[::-1]), ("as heard", q)):
            r = irfft(F * np.conj(rfft(p.astype(np.float32), size)), size)[:n - m + 1]; r = np.where(va > m * .5, r / np.sqrt(np.maximum(va, 1)), 0); k = int(r.argmax()); s = r.copy(); s[max(0, k - 2000):k + 2000] = 0; out[way] = (k, r[k], s.max())
        k, best, second = out["reversed"]; want = round(place(t, m)); ok = abs(k - want) <= 3; hit += ok; rev += out["as heard"][1] > .3
        print(f"  {t:5} s | reversed: byte {k:9} likeness {best:.2f}, best elsewhere {second:.2f} | calculated {want:9}, off by {k - want:+} | not reversed: {out['as heard'][1]:.2f}", "FOUND" if ok else "")
    print("  within 3 bytes of the calculated place:", hit, "of", len(T), "| over 0.3 when not reversed:", rev)
search("HEARTHSTONE.EXE", sys.argv[2], 32., lambda t, m: 11236451 - t * 1500 - m)
search("DOOM3.EXE", sys.argv[3], 32.697826, lambda t, m: 5836800 - (t - 2.64) * R / 32.697826 - m)
print("RIGHT CHANNEL")
for a in (12, 52, 112, 182, 352, 642, 912, 1192, 1392, 1522):
    y = np.asarray(S[a * R:(a + 14) * R, 1], float); m = 11815; row = []
    for k in (1, 40):
        lo = int(11815.4 * k) - (300 if k == 1 else 60); c = [np.corrcoef(y[:m], y[d:d + m])[0, 1] for d in range(lo, lo + (600 if k == 1 else 120))]; j = int(np.argmax(c)); row += [f"{(lo + j) / k:.2f} ({c[j]:.3f})"]
    print(f"  from {a} s: distance to the next repeat {row[0]}; from 40 repeats {row[1]}")
