"""Pictures for the wiki. Usage: python -I draw.py OUT"""
import sys, numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
O = sys.argv[1]; BG = '#fcfcfb'; INK = '#0b0b0b'; MUTE = '#52514e'; BLUE = '#2a78d6'; GREY = '#b5b4ae'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'figure.facecolor': BG, 'axes.facecolor': BG, 'text.color': INK, 'xtick.color': MUTE, 'ytick.color': MUTE})
rows = lambda f: [l.rstrip('\n').split('\t') for l in open(f'{O}/{f}')][1:]
C = dict(K='#000000', R='#ff0000', G='#00ff00', B='#0000ff', Y='#ffff00', M='#ff00ff', C='#00ffff', W='#ffffff')
ms = lambda s: '%d:%04.1f' % (s // 60, s % 60)
R = rows('retio-changes.tsv')
fig, ax = plt.subplots(5, 10, figsize=(15, 11))
for a, r in zip(ax.flat, R):
    for y, line in enumerate(r[4].split()):
        for x, c in enumerate(line): a.add_patch(Rectangle((x, 4 - y), 1, 1, fc=C[c], ec='#777', lw=.6))
    a.set(xlim=(-.05, 5.05), ylim=(-.05, 5.05), aspect='equal'); a.axis('off')
    a.set_title(f'{r[0]}.  {ms(float(r[3]))}\n{r[2]} frames', fontsize=9)
fig.suptitle("RETIO: the 50 color grids in order, with start time and length (30 frames a second)", fontsize=14)
fig.subplots_adjust(left=.01, right=.99, bottom=.01, top=.91, hspace=.32, wspace=.1); fig.savefig(O + '/retio-grids.png', dpi=110); plt.close(fig)
ev = rows('sound-events.tsv')
def bare(a):
    for s in ('top', 'right', 'left'): a.spines[s].set_visible(False)
    a.spines['bottom'].set_color(GREY); a.tick_params(axis='y', length=0)
def timeline(v, T, title, starts):
    n = int(np.ceil(T / 30)); fig, ax = plt.subplots(n, 1, figsize=(14, 1.25 * n + 1))
    s = [float(e[2]) for e in ev if e[0] == v and e[1] == 'starts']
    for i, a in enumerate(ax):
        a.vlines(s, 0, .9, color=GREY, lw=1.5); a.vlines(starts, 1.1, 2, color=BLUE, lw=2.5)
        a.set(xlim=(i * 30, i * 30 + 30), ylim=(0, 2.1), yticks=[.45, 1.55], yticklabels=['sound starts', 'picture changes'])
        a.set_xticks(range(i * 30, i * 30 + 31, 5)); a.set_xticklabels(['%d:%02d' % divmod(t, 60) for t in range(i * 30, i * 30 + 31, 5)], fontsize=8); bare(a)
    fig.suptitle(title, fontsize=13); fig.tight_layout(rect=(0, 0, 1, .97)); fig.savefig(f'{O}/{v.lower()}-timeline.png', dpi=110); plt.close(fig)
timeline('WINGSET', 142.7, 'WINGSET: the 42 changes of the square, and the sound starts', [float(r[4]) for r in rows('wingset-changes.tsv')][1:])
timeline('RETIO', 203, 'RETIO: the 49 changes of the grid, and the sound starts', [float(r[3]) for r in R][1:])
L = rows('limit-sounds.tsv'); fig, a = plt.subplots(figsize=(14, 5))
for r in L:
    s, d, n = float(r[9]) / 60, float(r[3]) / 60, int(r[0]); rep = n <= 6 or n >= 19; lo = max(float(r[4]), 20)
    a.add_patch(Rectangle((s, lo), max(d, .12), float(r[6]) - lo, fc=BLUE if rep else GREY, ec=BG, lw=.5))
    a.text(s + d / 2, float(r[6]) * (1.12, 1.5, 2.0)[n % 3], r[0], ha='center', fontsize=8)
a.set(xlim=(0, 60), ylim=(20, 14000), yscale='log', xlabel='minutes'); a.set_yticks([50, 200, 1000, 4000]); a.set_yticklabels(['50 Hz', '200 Hz', '1,000 Hz', '4,000 Hz']); a.minorticks_off(); bare(a)
a.legend([Rectangle((0, 0), 1, 1, fc=BLUE), Rectangle((0, 0), 1, 1, fc=GREY)], ['heard twice: 1 to 6 come back as 19 to 24', 'heard once'], frameon=False, loc='upper left')
a.set_title('LIMIT: its 24 sounds, when they come and how high they are (middle 90% of the energy)', fontsize=13); fig.tight_layout(); fig.savefig(O + '/limit-timeline.png', dpi=110)
