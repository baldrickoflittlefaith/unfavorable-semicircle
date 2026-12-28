"""Where does the short file sit? Added after place.py showed it is not in posting order, and after the dots showed it runs backwards.
Colours: the file reversed, slid along the posted clips. Dots: each short clip looked up among the long file's clips by its dot places alone.
python3 -I place_short.py SHORT_CLIPS.npz LONG_CLIPS.npz"""
import sys, numpy as np
from collections import defaultdict, Counter
from PIL import Image
t = np.asarray(Image.open('sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png').convert('RGBA')).astype(int).reshape(-1,4,4)
post = np.flatnonzero(t[..., 3].min(1) > 0); A = t[post][..., :3]
z, l = np.load(sys.argv[1]), np.load(sys.argv[2]); c = z["colour"].astype(int)[::-1]; n = len(c); r = []
for s in range(len(post)-n+1):
    a = A[s:s+n]; ok = (np.abs(a-c) <= 40).all(2); la = a.max(2) > 40; lb = c.max(2) > 40
    r.append((ok[la].sum()/max(la.sum(),1)*ok[lb].sum()/lb.sum(), s, int(ok[la].sum()), int(la.sum()), int(ok[lb].sum()), int(lb.sum())))
r.sort(reverse=True); print("reversed, colours: best three slides", r[:3]); s = r[0][1]; print("DEPTH", post[s+n-1], "down to", post[s])
def places(z):
    o = defaultdict(set)
    for p, x, y, *k in z["dots"].tolist(): o[p].add((x, y))
    return [{(j,)+q for j in range(4) for q in o[f+j]} for f in z["first"].tolist()]
a, b = places(z), places(l); ix = defaultdict(list)
for i, q in enumerate(b):
    for v in q: ix[v].append(i)
m = [Counter(j for v in q for j in ix[v]).most_common(2) for q in a]
got = [int(post[k[0][0]]) for k in m]
print("by dots alone: share of dots found in best clip, lowest %.2f; in the runner-up, highest %.2f (clips with under 60 dots)" % (
    min(k[0][1]/len(q) for k, q in zip(m, a)), max(k[1][1]/len(q) for k, q in zip(m, a) if len(q) < 60)))
print("numbers go down by one posted clip each time:", got == [int(v) for v in post[s:s+n][::-1]])
