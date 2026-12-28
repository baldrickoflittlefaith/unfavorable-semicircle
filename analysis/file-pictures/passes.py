"""passes.py WORK RULE.pkl NAME ... : applies the fixed limit to the candidate places kept by real.py (WORK/r-NAME.pkl); prints every place that passes and draws all of them (WORK/pass-NAME-N.png), at the row length and beside five values more."""
import sys, pickle, numpy as np
from PIL import Image, ImageDraw
from detect import *
W, RULE = sys.argv[1:3]; rule, LIMS = pickle.load(open(RULE, "rb"))
def tile(v, a, n, w, p, big):
    q = v[a:a+max(n, 8*w)]; h = min(len(q)//w, 400); q = q[:h*w].reshape(h, w)[::-1]; lo, hi = np.percentile(q, (1, 99)); r = (np.clip((q-lo)/(hi-lo+1e-9), 0, 1)*255).astype("u1"); m = w//p
    ims = [np.repeat(r[:, :m*p].reshape(h, m, p)[:, :, [k]], 3, 2) for k in range(p)]+([r[:, :m*p].reshape(h, m, p)[:, :, [2, 1, 0]]] if p >= 3 else []); s = max(1, min(6, big//m, 420//h)); return np.concatenate([np.pad(np.kron(i, np.ones((s, s, 1), "u1")), ((0, 0), (0, 6), (0, 0)), constant_values=24) for i in ims], 1)
for name in sys.argv[3:]:
    LIM = LIMS[0 if name == "genuine" else 1]
    tot = 0; n = 0; tag0 = {}
    for tag, rate, t0, size, at, X in pickle.load(open(W+"/r-%s.pkl" % name, "rb")):
        g = places(at, judge(rule, X), X, LIM); tot += size; k0 = tag.split(" ")[0] if name != "genuine" else tag.rsplit("|", 1)[0]; t = tag0.setdefault(k0 if name != "brill" else tag, [0, 0, 0]); t[0] += size; t[1] += len(g); t[2] += 1; v = np.load("%s/v-%s.npy" % (W, tag.replace(" ", "_").replace("/", "_"))) if g else None
        for r in g:
            x = r[6]; where = "byte %d" % (t0+r[1]) if name == "genuine" else "%.2f to %.2f s" % (t0+r[1]/rate, t0+(r[1]+r[2])/rate)
            print("%s-%d %s, %s: score %.1f, row %d = %.1f pixels of %d, %d rows, window %d; V %.2f H %.2f D %.2f C %.2f F %.2f planes %.2f off in the halves %.1f shorter %.2f seam %.1f equal %.2f/%.2f" % (name, n, tag, where, r[0], r[3], r[3]/r[4], r[4], r[2]//r[3], r[5], x[0], x[1], x[2], x[3], x[4], x[5], x[13], x[14], x[10], x[11], x[12]))
            a = tile(v, r[1], r[2], r[3], r[4], 200); b = tile(v, r[1], r[2], r[3]+5, 1, 400); H = max(a.shape[0], b.shape[0]); im = np.concatenate([np.pad(i, ((0, H-i.shape[0]), (0, 14), (0, 0)), constant_values=24) for i in (a, b)], 1); Image.fromarray(im).save(W+"/pass-%s-%d.png" % (name, n)); n += 1
    print("== %s: %d values, %d places pass (limit %.2f)" % (name, tot, n, LIM), {k: "%d sounds or stretches, %d values, %d pass" % (t[2], t[0], t[1]) for k, t in tag0.items()}, flush=True)
