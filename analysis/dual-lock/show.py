"""Draw a picture beside the view of a shape that fits it best.  python3 show.py RESULTS.tsv OUT.png SHAPE KIND PICTURE..."""
import sys
from search import *
import pics
from PIL import Image
def draw(pic, shape, p, q, big=220, n=300):
    V = shape.maps(p[:3], big, n, 1.2); T, M = pic.turn(p[3] * big, p[4], p[7], n, p[5] * big, p[6] * big); f = lambda a: ((a - a.min()) / (np.ptp(a) + 1e-9) * 255).astype(np.uint8)
    g = T[PI[q]]; d = V[0]; gy, gx = np.gradient(d); sh = f(np.clip(.5 + .22 * (-gx - gy), 0, 1) * (d > d.min() + 1e-3)); r = np.stack([f(g), f(V[MI[q]]), 0 * f(g)], -1)
    return np.concatenate([np.repeat(f(g)[..., None], 3, 2), np.repeat(f(V[MI[q]])[..., None], 3, 2), np.repeat(sh[..., None], 3, 2), r], 1)
if __name__ == "__main__":
    tsv, out, sn, kind, *names = sys.argv[1:]; P = pics.pictures(); S = Shape(pics.shapes()[sn], 400000); rows = [l.rstrip("\n").split("\t") for l in open(tsv)][1:]; ims = []
    for n in names:
        r = next(r for r in rows if r[0] == n and r[1] == sn and r[2] == kind); p = np.array(r[5].split(","), float); print(n, kind, r[3], r[4], p); ims.append(draw(Picture(P[n]), S, p, KINDS.index(kind)))
    Image.fromarray(np.concatenate(ims)).save(out)
