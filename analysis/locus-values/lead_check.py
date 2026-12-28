"""Second check, written apart from the other scripts: is LOCUS 2's sound a set of Windows programs, sent as A-law values, 360 a second, every second one turned over, every second one a file byte?
The scale, sign and half are fixed on one sentence, "This program cannot be run in DOS mode." Then other texts are looked for, which the first test did not use. Score: root mean square miss in units of 1/128 of full height, with only the slow drift (one offset) free; smallest in the whole sound.
Control: 8 mixtures of the same text, in which zero bytes keep their places.
A FIRST FORM scored by correlation, with the scale free. It proved nothing: texts in two-byte letters, with a zero after each, matched at 0.99 in every sound (first run kept in lead_check_first.txt).
   python lead_check.py SOUND.webm [SOUND.webm ...]"""
import sys, subprocess, numpy as np
from scipy.signal import fftconvolve
R = 360.; SR = 2880
def alaw(b):                                    # G.711: byte -> height, full scale 1
    a = (np.asarray(b, int) ^ 0x80) ^ 0x55; e = (a >> 4) & 7; m = a & 15; v = np.where(e == 0, m * 16 + 8, (m * 16 + 264) << np.maximum(e - 1, 0)); return np.where(a & 128, v, -v) / 32768.
wide = lambda s: s.encode("utf-16le"); DOS = b"This program cannot be run in DOS mode.\r\r\n$"
txt = {"manifest": b'<assembly xmlns="urn:schemas-microsoft-com:asm.v1" manifestVersion="1.0">', "execution level": b'<requestedExecutionLevel level=', "KERNEL32.dll": b"\0KERNEL32.dll\0", "MSVC runtime": b"Microsoft Visual C++ Runtime Library", "VS_VERSION_INFO": wide("VS_VERSION_INFO"), "OriginalFilename": wide("OriginalFilename"), "FileDescription": wide("FileDescription"), "ProductVersion": wide("ProductVersion")}
rng = np.random.default_rng(3)
def miss(y, h):                                  # y in units; offset free
    n = len(h); z = h - h.mean(); o = np.ones(n); s1 = fftconvolve(y, o, "valid"); s2 = fftconvolve(y * y, o, "valid"); c = fftconvolve(y, z[::-1], "valid"); return np.sqrt(np.maximum(s2 - s1 * s1 / n - 2 * c + (z * z).sum(), 0) / n)
def mix(t): b = np.frombuffer(t, np.uint8).copy(); q = b != 0; b[q] = rng.permutation(b[q]); return b
fixed = None
for f in sys.argv[1:]:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-af", "pan=mono|c0=c0", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, "<f4"); print(f.split("/")[-1][:9], "samples", len(x))
    P = [x[p::8].astype(float) for p in range(8)]; k = [((v - v.mean()) ** 4).mean() / v.var() ** 2 for v in P]; p = int(np.argmax(k)); v = P[p]; v = v * np.where(np.arange(len(v)) % 2, -1, 1)
    if fixed is None:
        h = alaw(np.frombuffer(DOS, np.uint8)); z = h - h.mean(); best = None
        for half in (0, 1):
            y = v[half::2][:2000]
            for i in range(len(y) - len(h)):
                w = y[i:i + len(h)]; w = w - w.mean(); r = (w @ z) / np.sqrt((w @ w) * (z @ z) + 1e-12)
                if best is None or abs(r) > abs(best[0]): best = (r, i, half, (w @ z) / (z @ z))
        fixed = best[2:]; print("  scale fixed on the DOS sentence at byte", best[1], "correlation %.3f" % best[0], "scale %.3f" % best[3])
    for half, g in ((fixed[0], fixed[1]),) if f == sys.argv[1] else [(a, b) for a in (0, 1) for b in (fixed[1], -fixed[1])]:
        y = v[half::2] / g * 128; print("  half", half, "scale %.3f" % g)
        for name, t in txt.items():
            m = miss(y, alaw(np.frombuffer(t, np.uint8)) * 128); o = np.sort([miss(y, alaw(mix(t)) * 128).min() for _ in range(8)]); j = np.argsort(m)[:2]; print(f"    {name:18s}{len(t):3d} bytes   miss {m[j[0]]:6.2f} at byte {j[0]:8d}    mixtures: smallest {o[0]:6.2f}, middle {o[4]:6.2f}")
