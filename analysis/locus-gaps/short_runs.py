"""Black runs of 3 to 59 frames, both versions (asked after the main result: LOCUS 2 and 10 have more black frames than the rest; no mark).
python3 -B analysis/locus-gaps/short_runs.py FOLDER_OF_NPZ > analysis/locus-gaps/results/short_runs.txt"""
import numpy as np, sys
for v in range(16):
    for w in ("webm", "rar"):
        z = np.load(f"{sys.argv[1]}/LOCUS-{v}.{w}.npz"); t, b = z["t"], z["yuv"][:, 0] < 40; e = np.flatnonzero(np.diff(np.r_[0, b.astype(int), 0])); x, y = e[::2], e[1::2]; L = y - x; k = np.flatnonzero((L >= 3) & (L < 60))
        print(f"LOCUS {v} {'VP8' if w == 'webm' else 'H.264'}: runs of one frame {(L == 1).sum()}, two {(L == 2).sum()}, 3 to 59 {len(k)}, together {L[k].sum()} frames, longest {L[k].max() if len(k) else 0}; those of 6 or more: {[(round(float(t[x[i]]), 2), int(L[i])) for i in k if L[i] >= 6][:20]}")
