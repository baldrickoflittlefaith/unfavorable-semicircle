"""Draws places.png from places.txt: where each of 40 pieces of LOCK's left channel fits best in each of the two programs. Also prints how much of each missed piece is zero.
  nice python3 -B analysis/lock-page/places_figure.py DOOM3.exe      (from the project's top folder; needs Pillow, matplotlib, numpy)"""
import re, sys, numpy as np
sys.path.insert(0, "analysis/shorter-pages"); from kit import *
P = {}; name = None
for l in open("analysis/lock-page/places.txt"):
    if l.startswith(("HEARTH", "DOOM")): name, size = l.split()[0], int(l.split()[1]); P[name] = (size, [])
    m = re.match(r"\s+(\d+) s \| reversed: byte\s+(\d+) .*calculated\s+(\d+), off by \S+ \|", l)
    if m: P[name][1].append((*map(int, m.groups()), "FOUND" in l))
im, d = sheet(1180); y = 0
for name, (size, L), lo, hi, title in (("HEARTHSTONE.EXE", P["HEARTHSTONE.EXE"], 8.6, 11.4, "Place in Hearthstone.exe"), ("DOOM3.EXE", P["DOOM3.EXE"], 3.3, 6.0, "Place in DOOM3.exe")):
    X = lambda t: 110 + t / 1645 * 860; Y = lambda b: y + 100 + (hi - b / 1e6) / (hi - lo) * 340
    n = sum(p[3] for p in L); words(d, 10, y + 44, f"{title}, million bytes", n=38); words(d, 10, y + 530, f"{n} of 40 pieces on the calculated line", ORANGE, 38)
    for v in np.arange(np.ceil(lo), hi, 1): d.line([110, Y(v * 1e6), 970, Y(v * 1e6)], fill="#3a3a3a", width=2); words(d, 90, Y(v * 1e6), f"{v:.0f}", DIM, 34, "rm")
    d.line([X(L[0][0]), Y(L[0][2]), X(L[-1][0]), Y(L[-1][2])], fill="#777777", width=4)
    for t, b, c, ok in L:
        if ok: d.ellipse([X(t) - 9, Y(b) - 9, X(t) + 9, Y(b) + 9], fill=ORANGE)
        else: d.ellipse([X(t) - 9, Y(b) - 9, X(t) + 9, Y(b) + 9], outline=BLUE, width=4)
    for t in (0, 5, 10, 15, 20, 25): words(d, X(t * 60), y + 478, str(t) + (" min" if t == 25 else ""), DIM, 34, "ms")
    y += 560
d.ellipse([14, 1140, 32, 1158], outline=BLUE, width=4); words(d, 48, 1162, "piece that fits best somewhere else", BLUE, 34)
im.save("analysis/lock-page/places.png", optimize=True)
D = np.fromfile(sys.argv[1], np.uint8)
for t, b, c, ok in P["DOOM3.EXE"][1]: print(t, "s", "found" if ok else "MISSED", "share of zeros in the calculated piece", round(float((D[c:c + 5872] == 0).mean()), 2), "in the picture part" if 5001216 <= c < 5468160 else "")
