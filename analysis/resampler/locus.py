"""locus.py: the saved curve of LOCUS (analysis/locus-dither/slow.txt, measured with the genuine libcef.dll) against every rule. Each saved point is a mean over half a hertz; the rules are averaged the same way. Floor -50 dB, set in CHECKS.txt."""
import os, re, numpy as np
from transfer import *
HERE = os.path.dirname(os.path.abspath(__file__)); T = open(HERE + "/../locus-dither/slow.txt").read().strip().split("\n"); V = {}
for a, b in zip(T[::2], T[1::2]): q = np.array(re.findall(r"(\d+):([-+][\d.]+)", b), float); V[re.match(r"LOCUS \d+", a)[0]] = (q[:, 0] / 180, q[:, 1])
V["both"] = (V["LOCUS 12"][0], (V["LOCUS 12"][1] + V["LOCUS 0"][1]) / 2)
def rule(n, hz): g = np.linspace(-.25, .25, 11); return np.array([np.interp((h + g) / 180, np.arange(0, 1.4, .0005), CURVES[n]).mean() for h in hz])
if __name__ == "__main__":
    for n, (u, m) in V.items():
        r = fit(u, m, -50, {k: rule(k, u * 180) for k in RULES}); print(f"{n}: -3 dB at u = {falls(u, m, -3.0103):.4f} | d (dB):", "; ".join(f"{k.split(' (')[0]} {r[k][0]:.2f}" for k in sorted(r, key=lambda k: r[k][0])))
    u, m = V["both"]; print("\npitch (Hz):", *(f"{h * 180:7.0f}" for h in u[5:])); print("LOCUS     :", *(f"{v:7.1f}" for v in m[5:]))
    for k in list(RULES)[:3] + ["libsamplerate best"]: print(f"{k.split(' (')[0]:18s}", *(f"{v:6.1f}" for v in dB(rule(k, u * 180))[5:]))
