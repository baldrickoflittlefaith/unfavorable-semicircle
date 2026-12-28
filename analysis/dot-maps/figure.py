# Draws a map: evened, other videos' average taken away, 8 pixels a place, from -3 to +4 standard deviations; MP4 left, WebM right. Use: python3 -B figure.py WORK made NAME OUT.png | real NAME OUT.png
import sys
import numpy as np
from PIL import Image
from gate import thin
from measure import even, views, clear
S, kind, n, out = sys.argv[1:]; P = []
for x in ('mp4', 'webm'):
    if kind == 'made':
        N = [l.split('\t')[0] for l in open('gate.tsv') if l.startswith('gate-n')]; w = lambda g: even(views(thin(np.load('%s/%s-%s.npz' % (S, g, x))['H']))[0]); z = clear(w(n), np.mean([w(g) for g in N if g != n], 0))
    else: z = np.load(S + '/cleared.npz')['%s|%s' % (n, x)]
    P.append(np.kron(np.clip((z / z.std() + 3) / 7 * 255, 0, 255).astype(np.uint8), np.ones((8, 8), np.uint8)))
Image.fromarray(np.hstack([P[0], np.full((384, 16), 255, np.uint8), P[1]])).save(out, optimize=True)
