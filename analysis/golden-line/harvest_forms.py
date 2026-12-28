"""Forms of HARVEST's sentence in the drawing with Verdana's widths and DejaVu Sans's letters. python -B analysis/golden-line/harvest_forms.py"""
import sys; sys.path.insert(0, 'analysis/golden-line')
from verdana import *
VW.update({';': 454, '?': 545, '(': 454, ')': 454, '-': 454, '—': 1000}); T0, S = harvest()
def like(t, cut=None):
    g, w = vgrey(t, 5); o = outline(np.pad(g > LIMIT, ((8, 8), (8, 80)))).astype(float); return max(float(unit(o[8 + FOOT - 8 + y:8 + FOOT + 4 + y, 16 + x:338 + x]).ravel() @ T0) for y in range(-4, 5) for x in range(-6, 7)), w
for n, t in (('as on the page', S), ('semicolon', S.replace('artworks,', 'artworks;')), ('no comma', S.replace('artworks,', 'artworks')), ('question mark for the dash', S.replace('–', '?')), ('hyphen', S.replace('–', '-')), ('long dash', S.replace('–', '—')), ('brackets', S.replace('– artworks,', '(artworks),')), ('"ge o" left blank', S.replace('range of', 'ran    f')), ('diverse group of', S.replace('range of', 'group of'))): print(n.ljust(28), 'likeness %.3f, width %d' % like(t))
