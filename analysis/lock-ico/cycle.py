"""Where in LOCK's left channel does a layer of 32 samples a byte sound? Question E, second form, in CHECKS.txt.
  python3 -I -B analysis/lock-ico/cycle.py LOCK.f32"""
import sys, numpy as np
x = np.memmap(sys.argv[1], "<f4", "r").reshape(-1, 2); R = 48000
def z(a, b, P): d = np.abs(np.diff(np.asarray(x[int(a * R):int(b * R), 0], float))); d = d - d.mean(); i = np.arange(len(d)); return abs((d * np.exp(-2j * np.pi * i / P)).sum()) / np.sqrt(len(d) / 2) / d.std()
near = [31.5 + .1 * k for k in range(11) if k != 5]; T = len(x) / R
E = [0, .3, .6, .9, 1.2, 10, 60, 120, 176, 200, 277, 300, 330, 360, 365.6, 370.8, 370.95, 371.2, 372, 374, 380, 390, 400, 420, 450, 480, 510, 530, 560, 600, 660, 720, 800, 900, 1000, 1100, 1200, 1300, 1400, 1500, T]
print("from, to (s) | 32-sample cycle | best of ten near cycles | 32.698-sample cycle (Doom 3)")
for a, b in zip(E, E[1:]): print(f"{a:8.2f} {b:8.2f} | {z(a, b, 32):7.1f} | {max(z(a, b, p) for p in near):5.1f} | {z(a, b, 32.6978):7.1f}")
