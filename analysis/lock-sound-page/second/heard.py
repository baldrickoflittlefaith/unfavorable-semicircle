"""Loudness of LOCK's two sides through the video, and the peaks of the clips. Run: python3 -B analysis/lock-sound-page/second/heard.py LOCK.f32"""
import sys, numpy as np
R = 48000; S = np.memmap(sys.argv[1], "<f4", "r").reshape(-1, 2); db = lambda v: 20 * np.log10(max(np.sqrt(np.mean(np.asarray(v, float) ** 2)), 1e-9))
print("length", len(S) / R, "| dB, 0 = the largest sample value a file can hold (1.0); peaks", np.abs(S[::7]).max(0).round(2))
print("first 3 s, steps of 0.1 s"); [print("  ", n, [round(db(S[int(i * R / 10):int((i + 1) * R / 10), c])) for i in range(30)]) for c, n in enumerate(("left ", "right"))]
for a, z in ((2, 26), (34, 96), (98, 370), (371, 800), (800, 1590), (1591, 1642), (1643, 1643.8), (1643.9, 1644.7)): q = S[int(a * R):int(z * R)]; print(f"{a:7} to {z:7} s: left {db(q[:, 0]):6.1f}, right {db(q[:, 1]):6.1f}")
for a in (1590, 1643): print(a, "s on, steps of 0.1 s", [[round(db(S[int((a + i / 10) * R):int((a + (i + 1) / 10) * R), c])) for i in range(16)] for c in (0, 1)])
