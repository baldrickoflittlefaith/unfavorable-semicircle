"""figure.py: gate.png from gate-made.tsv and gate-real.tsv. One point for each sound of the gate, measured whole (the channel with the lower chance)."""
import os, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); R = {}
KNOWN = ('LOYAL', 'LOVE', 'RATE', 'SNBROTHER16', 'NODE-melody')
for f in ('gate-made.tsv', 'gate-real.tsv'):
    for l in open(f'{H}/{f}').read().splitlines()[1:]:
        c = l.split('\t'); n = c[0].replace(' left', '').replace(' right', '')
        if 'part' in n: continue
        v = (float(c[10]), float(c[5])); R[n] = min(R.get(n, (9, 0)), v)
m = [v for n, v in R.items() if n.startswith('M ') or n in KNOWN]; x = [v for n, v in R.items() if not (n.startswith('M ') or n in KNOWN)]
plt.rcParams.update({'font.size': 17, 'text.color': '#e8e8e8', 'axes.labelcolor': '#e8e8e8', 'xtick.color': '#b8b8b8', 'ytick.color': '#b8b8b8', 'font.family': 'DejaVu Sans'})
fig, a = plt.subplots(figsize=(10, 7.2), dpi=100, facecolor='#0c0c0c'); a.set_facecolor('#0c0c0c')
for v, c, s, t in ((x, '#d95926', 's', f'{len(x)} other sounds'), (m, '#3987e5', 'o', f'{len(m)} pieces of music')): v = np.array(v); a.scatter(v[:, 1], v[:, 0], s=75, c=c, marker=s, edgecolors='#0c0c0c', linewidths=1.2, label=t, zorder=3, clip_on=False)
a.set_yscale('log'); a.set_ylim(1.3, 3e-5); a.axhline(.001, color='#b8b8b8', lw=1.5, ls=(0, (5, 4))); a.text(-11.8, .00087, 'criterion: 1 in 1,000', ha='left', va='bottom', fontsize=16)
a.set_yticks([1, .1, .01, .001, .0001]); a.set_yticklabels(['1', '1 in 10', '1 in 100', '1 in 1,000', '1 in 10,000']); a.set_xlabel('How well 12 steps to the octave fit (L)'); a.set_ylabel('Chance'); a.grid(color='#2a2a2a', lw=1); a.minorticks_off()
for s in a.spines.values(): s.set_visible(False)
a.legend(loc='lower right', bbox_to_anchor=(1, 1.0), ncol=2, frameon=False, fontsize=17, handletextpad=.2); fig.tight_layout(); fig.savefig(f'{H}/gate.png'); print(len(m), len(x), 'music with L of 19 or more above the criterion:', sum(v[1] >= 19 and v[0] > .001 for v in m), 'highest L of the others:', max(v[1] for v in x))
