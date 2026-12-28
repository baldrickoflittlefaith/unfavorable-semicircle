"""After the marks, exploring only: where does the pair of GOLDEN's top left panel sit, by size of detail? With RAPID and BROTHER beside. nice PY -B analysis/turned/golden.py > .../golden.txt"""
import sys; sys.path[:0] = ["analysis/turned"]
from measure import *; from pictures import pictures
P = pictures(); g = P["GOLDEN whole (2022)"]; Q = {"BROTHER": P["BROTHER"], "RAPID": P["RAPID"], "GOLDEN top left, first (gaps filled)": P["GOLDEN top left, first"], "GOLDEN top left, copy of 2022": g[:376, :384], "GOLDEN top left, second": P["GOLDEN top left, second"]}
rng = np.random.default_rng(3); T = 64
for n, a in Q.items():
    a = fill(a); print(n)
    if n.startswith("GOLDEN top left, first"): print("   levels of brightness and how often:", *[f"{u:.0f}:{c}" for u, c in sorted(zip(*np.unique(np.round(a.max(2)[np.isfinite(Q[n][..., 0])] / 16) * 16, return_counts=True)), key=lambda t: -t[1])[:8]])
    for b in ((2.2, 3), (3, 4), (4, 5), (5, 6.5), (6.5, 8), (8, 11), (11, 16), (16, 25.6)):
        D, G = curves(a, T, b); q = judge(D, G, rng, 400, 4.); S = q["S"]; print(f"   detail of {b[0]} to {b[1]} pixels: " + " ".join(f"{t}: {S[(t + np.arange(-3, 4)) % 180].max():.2f}" for t in (0, 45, 90, 135)) + f" | limit {q['top']:.2f} | {text(q)}")
