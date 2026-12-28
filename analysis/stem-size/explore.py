"""Steps 4 and 5 of CHECKS.txt (chosen after the first results)."""
import sys, numpy as np
sys.path.insert(0, "analysis/stem-size"); from widths import *
Q = unrepeat(load("stem")); d = np.abs(np.diff(Q, axis=0)).max(1); e = np.flatnonzero(d > 3) + 1
print("4. Row link by part, highest peaks up to 6,000")
def peaks(r, lo=21, near=6, k=12):
    o = [w for w in range(lo, len(r) - near) if r[w] == r[max(1, w - near):w + near + 1].max()]; return sorted(o, key=lambda w: -r[w])[:k]
for a, b in [(0, 66000), (66000, 95000), (95000, 125000), (125000, 151000), (151000, 245000), (245000, 311000), (311000, 340000), (340000, 370000), (370000, 396000), (396000, 490000), (490000, 556000), (556000, 585000), (585000, 615000), (615000, 641000), (641000, 735000), (735000, 801000), (801000, 833333)]:
    r = link(Q[a:b], 6000); print(f"  {a:6d}-{b:6d}: " + ", ".join(f"{w} ({r[w]:.2f})" for w in peaks(r)))
print("5. Edges that meet another edge when the video is slid by S pixels (count, S from 5,000 to 520,000)")
x = np.zeros(len(Q)); x[e] = 1; m = 1 << 21; r = np.fft.irfft(np.abs(np.fft.rfft(x, m)) ** 2, m)[:520001]; n = len(Q); den = len(e) ** 2 / n * (n - np.arange(520001)) / n; z = (r - den) / np.sqrt(den)
z[:5000] = 0; o = np.argsort(-z)[:40]; print("  " + ", ".join(f"{i} ({r[i]:.0f}, luck {den[i]:.0f})" for i in o))
