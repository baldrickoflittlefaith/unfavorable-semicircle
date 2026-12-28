"""Draws share.png: which part of each identified file is played, on its true place in the file, and prints the totals.
Places: LOCK analysis/lock-sound-page/claims.tsv; LOCUS wiki/pages/second-channel/locus.md (starts of its soundtracks, each 4,716,896 bytes);
BRINE analysis/brine-cef/line.txt; BRILL 49999 analysis/brill-blocks/placed.tsv, right side only;
the game program: mnat's places. Run from the project folder: python3 -B analysis/audio-composites-page/share.py"""
import re, sys
sys.path.insert(0, 'analysis/shorter-pages'); import kit
num = lambda t: [int(v) for v in t]
line = open('analysis/brine-cef/line.txt').read()
brine = {k: [num(m) for m in re.findall(k + r'\s+(\d+) to\s+(\d+) \|', line)] for k in ('libcef', 'Qt5WebKit')}
B, P0, C0 = .78331644, .71512, 16362787  # length of a block in seconds, start of the grid, first byte of the library that is played
java = []  # right side of BRILL 49999, proven and likely stretches of the map
for l in list(open('analysis/brill-blocks/placed.tsv'))[1:]:
    c = l.split()
    if c[5] == 'OPEN': continue
    lo, n = min(float(c[2]), float(c[3])), int(c[1]) - int(c[0]) + 1
    java.append([round(C0 + 5000 * (P0 + lo * B)), round(C0 + 5000 * (P0 + (lo + n) * B))])
cut = 4716896
locus = [[a, a + cut] for a in (1810548, 6527445, 11244341, 15961237, 20678133, 28143578, 42294341, 47011237, 56445030)]
F = [('Fire effect', 'season 15', 8332, [[48, 8332]]), ('Hearthstone.exe', 'LOCK', 11631664, [[11236674 - 2470000, 11236674]]), ('DOOM3.exe', 'LOCK', 5836800, [[5836800 - 2410000, 5836800]]),
     ('libcef.dll 3.2272', 'BRINE', 54794752, brine['libcef']), ('Qt5WebKit.dll', 'BRINE', 30462464, brine['Qt5WebKit']), ('jfxwebkit.dll', 'BRILL 49999', 39300000, java),
     ('libcef.dll 3.2623', 'LOCUS', 73048064, locus), ('CNC3.exe', 'LOCUS', 1111304, [[0, 1111304]]), ('cnc3game.dat', 'LOCUS', 13669640, [[0, 10554125]])]
im, d = kit.sheet(20 + 104 * len(F))
for k, (n, v, size, parts) in enumerate(F):
    y = 20 + k * 104; got, end = 0, 0
    for a, b in sorted(parts): got += max(0, b - max(a, end)); end = max(end, b)
    print('%-20s %-12s %11d of %11d bytes = %5.1f %%, %d pieces' % (n, v, got, size, got / size * 100, len(parts)))
    kit.words(d, 14, y + 36, n, kit.INK, 36); kit.words(d, 400, y + 36, v, kit.DIM, 34); d.text((986, y + 36), ('%.0f%%' % (got / size * 100)), font=kit.font(36), fill=kit.ORANGE, anchor='rs')
    d.rectangle([14, y + 50, 986, y + 84], fill='#333336')
    for a, b in parts: d.rectangle([14 + a / size * 972, y + 50, max(15 + a / size * 972, 14 + b / size * 972), y + 84], fill=kit.ORANGE)
im.save('analysis/audio-composites-page/share.png', optimize=True)
