"""How upright are the background's lines in the community wiki's RAPID_shift.png? Same measure as part 4 of measure.py. Run from the project folder: nice python3 analysis/rapid-page/community_shift.py"""
import numpy as np
from PIL import Image
a = np.array(Image.open("sources/community-wiki/docs/RAPID_shift.png").convert("L")).astype(int); print("size", a.shape, "lit", (a > 127).mean().round(3)); r, c = np.nonzero(a[200:410] > 127)
def crowd(k): return np.mean([(np.bincount(np.floor(k - k.min() + d).astype(int)).astype(float) ** 2).sum() for d in (0, .25, .5, .75)]) / len(k)
S = np.arange(-.08, .0801, .0025)
for o in (0, 95, 185, 370): u = (c >= o) & (c < o + 50); z = [crowd(c[u] - s * r[u]) for s in S]; print(f"columns {o} to {o + 49}: {u.sum()} pixels, best slope {S[int(np.argmax(z))]:+.4f}")
