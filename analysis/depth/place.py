"""Check B and C: put the clips of a joined file on the composite. python3 -I place.py CLIPS.npz OUT.npz"""
import sys, json, re, numpy as np
from PIL import Image
t = np.asarray(Image.open('sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png').convert('RGBA')).astype(int)
have = t.reshape(-1, 4, 4)[..., 3].min(1) > 0; comp = t.reshape(-1, 4, 4)[..., :3]
z = np.load(sys.argv[1]); c = z["colour"].astype(int); n = len(c)
post = np.flatnonzero(have)                   # clip numbers that exist
tw = {int(re.search(r'DEPTH (\d+)', x['text']).group(1)): x for x in json.load(open('analysis/tweets/depth.json'))}
ms = {k: x['extended_entities']['media'][0]['video_info'].get('duration_millis') for k, x in tw.items()}
A = comp[post]; lit = A.max(2) > 40; jl = c.max(2) > 40
def score(sel, idx):
    a, b, la, lb = A[idx], c[sel], lit[idx], jl[sel]
    ok = (np.abs(a - b) <= 40).all(2)
    return ok[la].sum(), la.sum(), ok[lb].sum(), lb.sum()
r = []
for s in range(0, len(post) - n + 1):
    a, la, b, lb = score(slice(0, n), slice(s, s + n)); r.append((a / max(la, 1) * b / max(lb, 1), s, a, la, b, lb))
r.sort(reverse=True); print("whole file slid along the posted clips; best five (score, slide, right/lit in composite, right/lit in file):")
for q in r[:5]: print("  %.3f slide %d  %d/%d  %d/%d" % q)
# pieces of 50, best slide near the running one; then path by dynamic programming: each file clip -> post index, never backwards
pieces = []
for i in range(0, n - 49, 50):
    if jl[i:i+50].sum() < 8: pieces.append((i, None)); continue
    q = max(((lambda v: (v[0]/max(v[1],1)*v[2]/max(v[3],1), -s))(score(slice(i, i+50), slice(s, s+50)))) for s in range(0, len(post)-49))
    pieces.append((i, -q[1], round(q[0], 3), int(post[-q[1]])))
prev = None
for p in pieces:
    if p[1] is not None and p[1] - p[0] != prev: print("  from file clip", p[0], "slide", p[1] - p[0], "score", p[2], "DEPTH", p[3]); prev = p[1] - p[0]
print("pieces", len(pieces), "used", sum(p[1] is not None for p in pieces))
