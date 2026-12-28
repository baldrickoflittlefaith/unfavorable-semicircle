"""rows.py : row lengths, counted in steps of the clock, of all sounds with a clock on a ladder. Multiples of 4?"""
import pickle
from records import *
from scipy.stats import binom
from collections import Counter
def lad(r): s = 12*np.log2(SR/r); return min(abs((s-o+.125) % .25-.125) for o in (.01, .135)) <= .02
def row(v):
    s = v-uniform_filter1d(v, 301); F = np.abs(rfft(s, 2*len(s)))**2; a = irfft(F)[:min(400, len(v)//3)]
    if len(a) < 20: return 0, 0
    a = a/a[0]; f = a[1:-1]; pk = [i+1 for i in range(5, len(f)) if a[i+1] > a[i] and a[i+1] >= a[i+2]]
    if not pk: return 0, 0
    m = max(a[p] for p in pk); p = next(p for p in pk if a[p] >= .85*m); return p, a[p]                      # the shortest of nearly equal rows
for s in ("BE", "RATE"):
    V = pickle.load(open(f"{W}/{s}/values.pkl", "rb")); real = set(); wrong = set(); q = Counter()
    for v in V:
        if not lad(v[4]): continue
        p, a = row(v[5])
        if a >= .3: real.add((v[0], v[1], round(12*np.log2(SR/v[4]), 1), p)); 
        x = np.array(load(v[0])[int((v[2]+.004)*SR):int((v[2]+v[3]-.004)*SR), "LR".index(v[1])], float); y = upsample(x)
        for u in WRONG[::3]:
            p, a = row(at(y, np.arange(0, len(x)/SR-1/v[4], 1/(v[4]*u))))
            if a >= .3: wrong.add((v[0], v[1], round(12*np.log2(SR/v[4]), 1), p))
    tr = {(k, p) for k, _, _, p in real}; tw = {(k, p) for k, _, _, p in wrong}; n4 = sum(p % 4 == 0 for _, p in tr)
    print(f"{s}: different (soundtrack, row): {len(tr)}, multiples of 4: {n4} ({n4/max(1, len(tr)):.0%}), chance {binom.sf(n4-1, len(tr), .25):.1e} | at wrong clocks: {len(tw)}, multiples of 4: {sum(p % 4 == 0 for _, p in tw)} ({np.mean([p % 4 == 0 for _, p in tw]):.0%})"); print("   rows (times):", Counter(p for *_, p in real).most_common(25))
