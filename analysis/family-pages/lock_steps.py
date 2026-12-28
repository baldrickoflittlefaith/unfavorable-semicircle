"""LOCK, step by step, for its wiki page: every figure in the three procedures measured again, with the real numbers at each step.
Written for this page; it shares no code with the older scripts. The sound is read piece by piece from the disk.
  ffmpeg -i one-offs/first-channel/*LOCK-P5* -map 0:a -f f32le LOCK.f32
  nice python3 -B analysis/family-pages/lock_steps.py LOCK.f32 DOOM3.exe > analysis/family-pages/lock_steps.txt      (from the project's top folder)
DOOM3.exe is version 1.3.1, from id Software's official patch; its address and checksum are in analysis/lock-icons/sources.txt. It is only read, never run."""
import sys, subprocess, glob, hashlib, numpy as np
from PIL import Image
R = 48000; S = np.memmap(sys.argv[1], "<f4", "r").reshape(-1, 2); exe = np.fromfile(sys.argv[2], np.uint8)
cor = lambda a, b: float(np.corrcoef(np.ravel(a), np.ravel(b))[0, 1])
print("sound:", len(S), "samples on each side,", round(len(S) / R, 2), "s; DOOM3.exe:", len(exe), "bytes, sha256", hashlib.sha256(exe.tobytes()).hexdigest()[:16])

print("\nPICTURE")
V = np.fromfile("viewer/composites/one-offs/lock.rgb", np.uint8).reshape(-1, 3).astype(float); n = len(V); g = V.mean(1)
print("P1. frames", n, "at 30 a second =", round(n / 30, 2), "s")
f0 = 25000; video = glob.glob("one-offs/first-channel/*LOCK-P5*")[0]
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{f0 / 30 - .001:.4f}", "-i", video, "-frames:v", "8", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, 50, 50, 3).astype(int)
for i, q in enumerate(F):
    m = np.median(q.reshape(-1, 3), 0).astype(int); d = q.sum(2); y, x = np.unravel_index(d.argmin(), d.shape); print(f"   frame {f0 + i}: middle colour {m.tolist()}, saved list {V[f0 + i].astype(int).tolist()}, darkest pixel column {x} row {y}, {q[y, x].tolist()}")
like = {d: cor(g[:-d], g[d:]) for d in range(60, 400)}
print("P2. likeness of each frame to the one N later:", {d: round(like[d], 3) for d in (150, 190, 195, 196, 197, 198, 199, 205, 250)}, "best", max(like, key=like.get), "median 60 to 399:", round(float(np.median(list(like.values()))), 3), "best more than 15 from 197:", round(max(v for d, v in like.items() if abs(d - 197) > 15), 3))
w = []
for k in (1, 5, 10, 20, 30):
    c = {d: cor(g[:-d], g[d:]) for d in range(int(197 * k) - 2 * k, int(198 * k) + k)}; b = max(c, key=c.get); w.append(b / k); print(f"    {k} rows apart: best distance {b} frames, likeness {c[b]:.3f}, so a row is {b / k:.2f}")
print("P3. size: rows =", round(n / 197.36, 2), "; speed for a square of 250:", round(62500 / n * 30, 4), "pixels a second")
P = np.asarray(Image.open("sources/community-wiki/docs/june_22_LOCK_version.png").convert("RGB")).reshape(-1, 3).astype(float)
i = np.floor(np.arange(n) * 19 / 15 + .35).astype(int); ok = i < 62500; seen = np.zeros(62500, bool); seen[i[ok]] = True
print("P4. frame number x 19/15 + 0.35, rounded down: first ten", i[:10].tolist(), "; last", i[-1], "; pixels no frame shows", int((~seen).sum()), "; likeness to the 2022 picture", round(cor(V[ok], P[i[ok]]), 5))

def lefts(t, secs, ch=0): a = int(round(t * R)); return np.asarray(S[a:a + int(round(secs * R)), ch], float)
def cells(start, step, count, ch=0):
    """mean of the wave in each of `count` steps of `step` samples from sample `start`, with fractions of a sample shared out"""
    out = []
    for a in range(0, count, 200000):
        m = min(200000, count - a); s = start + a * step; b = int(s) - 1; b = max(b, 0); v = np.asarray(S[b:b + int(m * step) + 4, ch], float); c = np.r_[0, np.cumsum(v)]; e = s - b + np.arange(m + 1) * step; out.append(np.diff(np.interp(e, np.arange(len(c)), c)) / step)
    return np.concatenate(out)

print("\nLEFT CHANNEL, ICON")
a = np.asarray(S[64:64 + 264 * 256 * 128, 0], float).reshape(-1, 128); peak = a.max(1); k = 60 * 375
print("L1. 14 peaks from 1:00.001 on, one every 128 samples:", peak[k:k + 14].round(2).tolist(), "; lowest point between them", round(float(a[k:k + 14].min()), 2))
h = peak[35 * 375:95 * 375]; c = {d: cor(h[:-d], h[d:]) for d in range(60, 400)}
print("L2. peaks, 0:35 to 1:35, likeness to the one N later:", {d: round(c[d], 3) for d in (192, 250, 255, 256, 257)}, "best", max(c, key=c.get), "best more than 10 away", round(max(v for d, v in c.items() if abs(d - 256) > 10), 3))
print("L3. a Windows icon file read backwards at 1,500 bytes a second (32 samples a byte), from 1.22 s:"); t = 1.22
for q, nx in zip((256, 192, 128, 96, 64), (192, 128, 96, 64, 0)):
    e = t + q * q * 4 / 1500; mask = nx * (-(-nx // 32) * 4); print(f"    {q} pixels: {q * q * 4} bytes, {t:.2f} to {e:.2f} s" + (f"; then 40 bytes of header and {mask} of mask, {(40 + mask) / 1500:.2f} s" if nx else "")); t = e + (40 + mask) / 1500

print("\nLEFT CHANNEL, PROGRAM")
PER = 32.698; T0 = 2.64; N = len(exe); fast = lambda v: v - np.convolve(v, np.ones(9) / 9, "same")
at = lambda p, L: T0 + (N - p - L) * PER / R          # when a stretch of L bytes from byte p should be heard
total = int((len(S) - 2) / PER) - 1; X = [fast(cells(o, PER, total)) for o in (0, 11, 22)]; m = 2 ** 22; FX = [np.fft.rfft(v, m) for v in X]; CX = [np.r_[0, np.cumsum(v ** 2)] for v in X]; L = 20000; hit = 0
print("E1. ten stretches of 20,000 bytes, places set beforehand (3,470,000 and every 220,000 on), each sought in the whole channel; found if within 1 s of the calculated time")
for p in range(3470000, 5650001, 220000)[:10] if 0 else [3470000 + 220000 * j for j in range(10)]:
    s = fast(exe[p:p + L][::-1].astype(float)); s = (s - s.mean()) / max(s.std(), 1e-9); fs = np.conj(np.fft.rfft(s, m)); best = (0, 0); alt = 0
    for o, v, fv, cv in zip((0, 11, 22), X, FX, CX):
        q = np.fft.irfft(fv * fs, m)[:len(v) - L] / np.sqrt(np.maximum(cv[L:len(v)] - cv[:len(v) - L], 1e-9) * L); j = int(abs(q).argmax())
        if abs(q[j]) > abs(best[0]): best = (float(q[j]), (j * PER + o) / R); keep = q
    j = int(best[1] * R / PER); z = abs(keep).copy(); z[max(0, j - 3000):j + 3000] = 0; good = abs(best[1] - at(p, L)) < 1; hit += good
    print(f"    bytes {p} on: likeness {best[0]:+.3f} at {best[1]:.2f} s, calculated {at(p, L):.2f} s, best elsewhere {z.max():.3f}", "FOUND" if good else "")
print("   found", hit, "of 10")
import struct
def bitmap(w, h, bits):                                 # find a picture in the program by its 40-byte header
    k = exe.tobytes().find(struct.pack("<IiiHH", 40, w, h, 1, bits)); return k + 40
for name, w, h, bits, hh in (("cube", 190, 190, 24, 190), ("ball", 202, 201, 24, 201), ("star, 48 pixels", 48, 96, 32, 48)):
    p = bitmap(w, h, bits); row = (w * bits // 8 + 3) // 4 * 4; L_ = row * hh; print(f"E2. {name}: pixels begin at byte {p}; {row} bytes a row, {row * PER:.1f} samples; {L_} bytes; calculated {at(p, L_):.2f} to {at(p, 0):.2f} s")

print("\nRIGHT CHANNEL")
for t in (20, 312, 1200, 1530):
    v = lefts(t, 4, 1); best = max(((cor(v[:-d], v[d:]), d) for d in range(11700, 11931)), key=lambda q: q[0]); print(f"R1. {t} s: strongest repeat {best[1]} samples ({best[0]:.4f})")
v = lefts(312, 8, 1); u = np.arange(0, len(v) - 3 * 11830, 3.); I = np.arange(len(v)); y = np.interp(u, I, v); print("    finer, 312 s, over three repeats:", max((cor(y, np.interp(u + 3 * d, I, v)), round(float(d), 1)) for d in np.arange(11805, 11826, .1)))
B = 11815.4; nb = int(len(S) / B) - 1; q = cells(72 * B / 160, B / 160, nb * 160, 1).reshape(nb, 160); d = np.diff(q, axis=1); s = np.array([cor(d[j], d[j + 1]) if d[j].std() > 1e-3 and d[j + 1].std() > 1e-3 else np.nan for j in range(nb - 1)])
print("R2. blocks", nb, "; neighbours that both hold sound:", int(np.isfinite(s).sum()), "; likeness over 0.9:", round(float(np.nanmean(s > .9)), 3), "; under 0.7:", int(np.nansum(s < .7)))
sp = np.zeros(1 << 15); 
for t in range(30, 1600, 40): z = lefts(t, (1 << 16) / R, 1); sp += (abs(np.fft.rfft(z * np.hanning(len(z)))) ** 2)[:1 << 15]
fr = np.arange(1 << 15) * R / (1 << 16); lev = lambda a, b: 10 * np.log10(sp[(fr >= a) & (fr < b)].mean()); print("R3. strength against 280 to 300 Hz, dB:", {a: round(float(lev(a, a + 10) - lev(280, 300)), 1) for a in (300, 310, 320, 330, 340, 360, 400)})
