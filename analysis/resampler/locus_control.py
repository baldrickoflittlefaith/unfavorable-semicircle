"""locus_control.py WORK CODEC EXT: controls for LOCUS, OURS throughout (CHECKS.txt)."""
import sys, subprocess, numpy as np
sys.argv = [sys.argv[0], "none", *sys.argv[1:]]
import run; from run import *; from locus import rule, V
codec, ext = sys.argv[3:5]; run.R = 8000; R = 8000; P = R / 360; rng = np.random.default_rng(7); b = rng.integers(0, 256, 240 * 360) ^ 0x55; g = b >> 4 & 7; m = b & 15; z = np.where(g == 0, 2 * m + 1, (2 * m + 33) << np.maximum(g - 1, 0)) * np.where(b & 128, 1, -1) / 4096.; N = 240 * R; T = 20 * R; hz = V["both"][0] * 180; tot = {}
C = {k: rule(k, hz) for k in RULES}; f = np.arange(int(200 * 20)) / T
for r in RULES:
    y, s = coded(ours(r, z, 0, 360, N), R, codec, "96k", ext); y = y[:, 0]; w = [(a, T) for a in range(0, N - T + 1, T // 2)]; h, q = solve(*gather(y, [(z, 0., P)], w, 0, 1 / T, len(f), .5)[:2]); u = f * 2 * P; c = None
    k = (u > .2) & (u < .6); D = np.arange(-60, 60, .05); t = D[np.abs(np.exp(2j * np.pi * np.outer(D, f[k])) @ (h[k, 0] * q[k, 0])).argmax()]; e = h[:, 0] * np.exp(2j * np.pi * f * t); v = np.array([np.abs((e * q[:, 0])[(f * R >= x - .25) & (f * R < x + .25)].sum()) / q[(f * R >= x - .25) & (f * R < x + .25), 0].sum() for x in hz]); d = dB(v); d -= np.median(d[(hz > 60) & (hz < 140)]); F = fit(hz / 180, d, -50, C); tot[r] = {k: F[k][0] for k in F}
    print(f"OURS by {r}: -3 dB at u = {falls(hz / 180, d, -3.0103):.4f}; 170 to 180 Hz:", *(f"{a:.1f}" for a in d[hz >= 169.5]), "| d:", "; ".join(f"{k.split(' (')[0]} {F[k][0]:.2f}" for k in sorted(F, key=lambda k: F[k][0])[:5]), flush=True)
print("named right:", sum(min(tot[r], key=tot[r].get) == r for r in RULES), "of", len(RULES)); K = list(RULES); sep = lambda a, b: tot[a][b] >= 2 * tot[a][a] and tot[a][b] >= tot[a][a] + .3; print("pairs NOT told apart:", [(a.split(" (")[0], b.split(" (")[0]) for i, a in enumerate(K) for b in K[i + 1:] if not (sep(a, b) and sep(b, a))])
