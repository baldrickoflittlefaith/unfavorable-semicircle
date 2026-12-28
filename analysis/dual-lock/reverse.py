"""The reverse test in plan.txt: a picture's brightness (and red, green, blue) as a height surface, fitted to the side of DUAL facing the viewer.
Miss = mean gap in depth, in DUAL's own levels, over every place where either has something; a gap over 30 levels, or a place only one of them covers, counts as 30.
Starts: the picture's 8 best depth and relief poses from search.py, and both ends of the blue axis at 24 turns, plain and mirrored. Height, up or down, is free.
python3 analysis/dual-lock/reverse.py SEARCH.tsv OUT.tsv [planted]      planted: LOCK and the other pictures on the made-up shape instead of DUAL"""
import sys
from search import *
import pics
B3, N3, CAP = 88, 176, 30.


def miss(p, pic, sh, c, want=False):
    d = p[:3] / np.linalg.norm(p[:3]); V = sh.maps(d, B3, N3, .6)[0] * sh.diam / B3; on = V > V.min() + 2; T, M = pic.turn(p[3] * B3, p[4], p[7], N3, p[5] * B3, p[6] * B3); h = T[c]; m = M & (h > p[10]); both = on & m
    if both.sum() < 300: return CAP
    e = np.minimum(np.abs(p[8] * h[both] + p[9] - V[both]), CAP).sum() + CAP * (on ^ m).sum(); return e / (on | m).sum()


def fit(pic, sh, c, p, seed, steps):
    r = np.random.default_rng(seed); p = np.array(p, float); e = miss(p, pic, sh, c); w0 = np.r_[.08, .08, .08, .05, 6, .03, .03, 0, .4, 12, 5]
    for i in range(steps):
        z = p + r.normal(size=11) * w0 * .99 ** (i * 400 / steps) * (r.random(11) < .5); z[3] = np.clip(z[3], .5, 1.5); z[10] = np.clip(z[10], 2, 80)
        if (x := miss(z, pic, sh, c)) < e: p, e = z, x
    return e, p


if __name__ == "__main__":
    P = {k: Picture(v) for k, v in pics.short(pics.pictures()).items()}; name = "planted 0.5 0" if "planted" in sys.argv else "DUAL"; sh = Shape(pics.planted(P["LOCK"].im, .5, 0) if "planted" in sys.argv else pics.shapes()["DUAL"], 90000); rows = [l.rstrip("\n").split("\t") for l in open(sys.argv[1])][1:]; pool = ThreadPoolExecutor(5); fh = open(sys.argv[2], "w"); fh.write("picture\tchannel\tmiss in levels\tdirection,size,turn,shift,mirrored,height,offset,cut\n")
    for n, pic in P.items():
        if not any(r[0] == n and r[1] == name for r in rows): continue
        at = [np.array(r[5].split(","), float) for r in rows if r[0] == n and r[1] == name and r[2].split(">")[1] in ("depth", "relief")] + [np.r_[0, 0, s, .9, t, 0, 0, m] for s in (1, -1) for t in range(0, 360, 15) for m in (0, 1)]; got = []
        for c, nm in enumerate(("bright", "red", "green", "blue")):
            g = pic.ch[c]; k = 60 / (np.percentile(g, 99.5) + 1); start = [np.r_[a, s * k, -s * 20, max(6, np.percentile(g, 50))] for a in at for s in (1, -1)]
            R = sorted(pool.map(lambda a: fit(pic, sh, c, a[1], a[0], 40), enumerate(start)), key=lambda a: a[0])[:5]; e, p = min(pool.map(lambda a: fit(pic, sh, c, a[1][1], 900 + a[0], 400), enumerate(R)), key=lambda a: a[0]); got.append(e); fh.write(f"{n}\t{nm}\t{e:.3f}\t" + ",".join(f"{x:.4f}" for x in p) + "\n"); fh.flush()
        print(f"{n:24s}", *("%.2f" % e for e in got), flush=True)
