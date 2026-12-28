"""Test R5 of CHECKS.txt: the wave against the stripes of the picture.   python -B stripes.py WEBM MP4 > stripes.txt"""
import sys, subprocess, numpy as np
from pathlib import Path
q = np.loadtxt(Path(__file__).parent / "wave.tsv", skiprows=1); k = np.arange(1, 46); c = (q[:, 1] * np.exp(1j * q[:, 2]))[:45]; rng = np.random.default_rng(4)
PART = [(0, 17), (17, 20), (20, 40), (40, 60), (60, 80), (80, 100), (100, 120), (120, 140), (140, 154), (154, 208)]; SH = np.arange(110) / 110
def lines(p):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", p, "-map", "0:v:0", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout, np.uint8).reshape(-1, 52, 52, 3).astype(float).mean(3); o = {}
    for a, e in PART:
        m = np.median(x[a:e], 0); d = np.array([np.diagonal(m, j).mean() for j in range(-45, 46)])
        o[a] = [("rows", m.mean(1), np.arange(52) / 52), ("columns", m.mean(0), np.arange(52) / 52), ("diagonals", d, np.arange(91) / 91), ("other diagonals", np.array([np.diagonal(m[:, ::-1], j).mean() for j in range(-45, 46)]), np.arange(91) / 91)]
    return o
TURNS = np.arange(.5, 2.01, .05)
def search(cs, y, pos):                         # cs (waves, 45) -> best likeness of each wave over sizes, shifts, directions, signs
    z = (y - y.mean()) / (y.std() + 1e-9); best = np.zeros(len(cs)); at = [None] * len(cs)
    for t in TURNS:
        kk = k[k * t < len(y) / 2]                 # what the line of pixels can hold
        for back in (0, 1):
            C = np.conj(cs) if back else cs; B = np.exp(2j * np.pi * np.outer(kk, t * pos)); Q = np.exp(2j * np.pi * np.outer(kk, SH)); u = np.real(np.einsum("wk,kp,ks->wsp", C[:, :len(kk)], B, Q, optimize=True)); u -= u.mean(2, keepdims=True); r = abs(u @ z) / (np.sqrt((u ** 2).sum(2) * len(z)) + 1e-12); m = r.max(1)
            for i in np.flatnonzero(m > best): best[i] = m[i]; at[i] = (round(t, 2), "backwards" if back else "forwards")
    return best, at
L = [lines(p) for p in sys.argv[1:3]]; R = abs(c) * np.exp(2j * np.pi * rng.random((1000, 45)))
for a, e in PART:
    for j in range(4):
        v = [search(c[None], *L[i][a][j][1:]) for i in (0, 1)]
        if L[0][a][j][1].std() < 3: continue
        b = np.concatenate([search(R[i:i + 100], *L[0][a][j][1:])[0] for i in range(0, 1000, 100)]) if v[0][0][0] > .75 or j in (0, 2) else None
        print("frames %3d-%3d %-15s likeness %.3f and %.3f (turns, direction %s)" % (a, e - 1, L[0][a][j][0], v[0][0][0], v[1][0][0], v[0][1][0]), "" if b is None else "| random phases: middle %.3f, highest %.3f, as high %.1f%%" % (np.median(b), b.max(), 100 * (b >= v[0][0][0]).mean()), flush=True)
