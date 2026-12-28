"""Pairs of faint lines beside WINGSET's tone. Later addition 5 of CHECKS.txt. From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/wingset-page/pairs.py MP4 > analysis/wingset-page/pairs.txt
MP4 = the file "Second YouTube/♐WINGSET.mp4" from the archive of 2023"""
import sys, subprocess; sys.path.insert(0, "analysis/wingset-page")
from measure import *
PS = [(47.87, 47.98), (49.76, 49.9), (50.34, 50.49), (51.63, 51.78), (52.18, 52.35), (53.57, 53.68), (54.12, 54.27)]; F = np.arange((1 << 17) + 1) * R / (1 << 18)
def look(name, x):
    G = np.zeros(len(F))
    for a, b in PS: v = x[int(a * R):int(b * R)]; w = np.blackman(len(v)); G += (np.abs(np.fft.rfft(v * w, 1 << 18)) * 2 / w.sum()) ** 2 / len(PS)
    o = []
    for c in [215] + [2400 * k + s * 215 for k in (1, 2, 3, 4, 5) for s in (-1, 1)]: m = abs(F - c) < 45; o.append((F[m][G[m].argmax()], 10 * np.log10(G[m].max()), 10 * np.log10(np.median(G[abs(F - c) < 300]))))
    print(name); print("   pitch, level against the tone, and usual level around it, dB:", "; ".join(f"{f:.0f} Hz {l - o[0][1]:.0f} ({u - o[0][1]:.0f})" for f, l, u in o))
x = snd("WINGSET-*")[:, 0]; look("WebM", x)
y = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", sys.argv[1], "-map", "0:a:0", "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float); look("MP4", y)
t = np.arange(60 * R) / R; k = np.arange(60 * 2400 + 2) / 2400; look("made by this project: 215.2 Hz at 2,400 values a second, straight lines between them", .25 * np.interp(t, k, np.sin(2 * np.pi * 215.2 * k)))
