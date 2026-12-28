"""The breaks as counted by gate.py: how they grow, and how much sound lies between them.  python -B analysis/relock-page/breaks.py"""
import re, numpy as np
R = [(float(a), int(b), int(c), int(d)) for a, b, c, d in re.findall(r"(\d+\.\d):(\d+)\+(\d+);(\d+)", open("analysis/relock-page/gate.txt").read())]
left = [r for r in R if r[0] < 1 or r[0] == 864.6 or min(r[1:3]) < max(r[1:3]) / 2 - 1]; K = [r for r in R if r not in left]; print("pairs", len(R), "; left out:", left, "; breaks", len(K))
t, a, b, d = np.array(K).T; s = a + b; p = np.polyfit(t, s, 1); print("silent periods = %.3f + %.4f x seconds; spread about the line %.1f; correlation %.3f" % (p[1], p[0], (s - np.polyval(p, t)).std(), np.corrcoef(t, s)[0, 1]), "; before and after: middle", np.median(a), np.median(b), "; differ by more than 2 in", int((abs(a - b) > 2).sum()))
j = np.flatnonzero((d > 470) & (d < 560) & np.r_[False, (np.diff(t) < 9.2)]); g = d[j]; between = g - (b[j - 1] + a[j]) - 1
print("neighbouring breaks:", len(j), "; distance from", g.min(), "to", g.max(), "periods =", (g.min() / 61).round(2), "to", (g.max() / 61).round(2), "s")
print("sounding stretch between them, periods: middle", np.median(between), "middle 90%", np.percentile(between, [5, 95]), "=", (np.percentile(between, [5, 50, 95]) / 61).round(2), "s")
for lo, hi in ((0, 300), (300, 600), (600, 900), (900, 1200), (1200, 1500), (1500, 1660)):
    m = (t[j] >= lo) & (t[j] < hi); n = (t >= lo) & (t < hi); print(f"  {lo}-{hi} s: distance {np.median(g[m]):.0f} periods = {np.median(g[m]) / 61:.2f} s; silent {np.median(s[n]):.0f} = {np.median(s[n]) / 61:.2f} s; between {np.median(between[m]):.0f} = {np.median(between[m]) / 61:.2f} s")
print("first break", K[0], " last", K[-1])
