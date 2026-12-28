"""RUN's chords by a second way that shares no code with chords4.py (CHECKS.txt, 3): the spectrum of each side is rebuilt from played notes
   with four overtones each (non-negative least squares), one second at a time; the middle over a piece decides.
   OMP_NUM_THREADS=1 nice PYTHON -B analysis/run-song/chords_b.py RUN.mp4 > analysis/run-song/chords_b.txt      (project folder; numpy, scipy, ffmpeg)"""
import json, os, subprocess, sys
import numpy as np
from scipy.optimize import nnls
HERE = os.path.dirname(os.path.abspath(__file__)); names = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
raw = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-t", "150", "-i", sys.argv[1], "-map", "0:a:0", "-ar", "3000", "-ac", "2", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2)
SR = 3000; N = 4096; win = np.blackman(N); q = np.arange(34, 80, 1 / 5); centre = 440 * 2 ** ((q - 69) / 12); freq = np.arange(N * 2 // 2 + 1) * SR / (2 * N); at = np.searchsorted(freq, centre)
def frame(t):
    out = 0; i = int(t * SR) - N // 2
    for c in (0, 1):
        m = np.abs(np.fft.fft(raw[i:i + N, c] * win, 2 * N))[:N + 1]; v = np.array([m[max(0, k - 2):k + 3].max() for k in at]); out = out + v
    fl = np.array([np.percentile(out[max(0, k - 10):k + 11], 40) for k in range(len(out))]); return np.sqrt(np.clip(out / fl - 1, 0, 8))   # above the floor, compressed
keys = np.arange(36, 73); B = np.zeros((len(q), len(keys)))
for j, k in enumerate(keys):
    for h, g in ((1, 1), (2, .5), (3, .3), (4, .2)): B[:, j] += g * np.exp(-.5 * ((q - k - 12 * np.log2(h)) / .28) ** 2)
def octave(a, b):
    W = np.median([nnls(B, frame(t))[0] for t in np.arange(a + .8, b - .5, .25)], 0); o = np.zeros(12); np.add.at(o, keys % 12, W); return o, W
shape = {"": [0, 4, 7], "m": [0, 3, 7], "maj7": [0, 4, 7, 11], "m7": [0, 3, 7, 10], "7": [0, 4, 7, 10], "sus4": [0, 5, 7], "dim": [0, 3, 6]}
def name(o):                       # correlation with each chord's pattern
    best = []
    for r in range(12):
        for s, v in shape.items(): t = np.zeros(12); t[[(r + i) % 12 for i in v]] = 1; best.append((np.corrcoef(o, t)[0, 1], names[r] + s))
    return sorted(best, reverse=True)
G = json.load(open(HERE + "/chords4.json")); rows = [g for g in G["chords"] if g[0] > 47]; mine = []
print("start | first program | second program (likeness), runner-up | strengths C to B")
for a, c, *_ in rows: o, W = octave(a, a + G["length"]); n = name(o); mine.append(n[0][1]); print(f"{a:6.1f} {c:6s} {n[0][1]:6s} {n[0][0]:.2f}  {n[1][1]:6s} {n[1][0]:.2f} |", " ".join(f"{v / o.max():.1f}" for v in o))
A = [g[1] for g in rows]; strip = lambda s: s.replace("maj7", "").replace("7", ""); rg = np.random.default_rng(2)
for lab, f in (("root and kind with the seventh", lambda s: s), ("without the seventh", strip)):
    a = np.array([f(s) for s in A]); b = np.array([f(s) for s in mine]); hit = (a == b).sum(); luck = np.array([(a == rg.permutation(b)).sum() for _ in range(10000)]); print(f"AGREEMENT, {lab}: {hit} of {len(a)}; the second answers in random order: {luck.mean():.1f} on average, as many in {100 * (luck >= hit).mean():.2f}%")
json.dump(mine, open(HERE + "/chords_b.json", "w"))
