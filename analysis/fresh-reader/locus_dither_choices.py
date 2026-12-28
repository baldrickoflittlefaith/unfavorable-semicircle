"""How far does the likeness of the dither in LOCUS 6 (0.930 on the page) depend on the 20,000 random memories?   python -B analysis/fresh-reader/locus_dither_choices.py VIDEOS TEN.s16
Part 1 runs the following of analysis/locus-page/v4/table.py with ten sets of memories (set 3 is the page's). Part 2 gives the heights that it reads, lowest pitches restored, to the separate program locus_sound_by_hand.py (TEN.s16: see there)."""
import os, sys
import numpy as np
H = 'analysis/locus-page/v4'; t = open(H + '/table.py').read().replace('os.path.dirname(os.path.abspath(__file__))', repr(os.path.abspath(H)))
a, b, c = t.index('q = run(); print('), t.index('def follow('), t.index('last = lambda n:'); g = {}
exec(t[:a] + t[b:c].replace('default_rng(3)', 'default_rng(CHOICE)') + 'last = lambda n: like(L[n[128:] & 255], lo[128:])\n', g)
for k in range(3, 13): g['CHOICE'] = k; print('project, set %d of memories: %.3f, random numbers one late %.3f' % (k, g['last'](g['follow']()), g['last'](g['follow'](late=1))), flush=True)
t = open('analysis/fresh-reader/locus_sound_by_hand.py').read(); sys.argv = [sys.argv[0], sys.argv[2]]; i = t.index('x, r = seek(second[:192])'); s = {}
exec(t[:i] + 'first = 7647.263\n' + t[t.index('# Step 3.'):t.index("print('dither of 896")], s); s['heard'] = g['lo'] * 252
print('separate program with the restored heights, five sets:', *('%.3f' % s['dither'](1479098033, start=k) for k in range(5)))
