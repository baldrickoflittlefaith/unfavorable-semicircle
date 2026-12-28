"""Tests of the gap-placing program on pictures where the answer is known: seasons whose order was scrambled, and a complete picture with videos taken out. Plan in CHECKS.txt.
Run from the project folder: TIMES_TMP=/an/empty/folder nice python3 -B analysis/missing-page/controls.py > analysis/missing-page/controls.txt"""
import sys; sys.path.insert(0, "analysis/season-times")
from common import *
from PIL import Image
def shuffled(x, r): return x[r.permutation(len(x))]
def pieces(x, r):
    cuts = [0]
    while cuts[-1] < len(x): cuts.append(cuts[-1] + int(r.integers(20, 61)))
    p = [x[a:b] for a, b in zip(cuts, cuts[1:])]; return np.concatenate([p[i] for i in r.permutation(len(p))])
def known():
    im = Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg").convert("RGB"); return np.asarray(im.crop((0, 0, im.width, im.width * 6 // 10)).resize((100, 60), Image.BOX)).astype(float).reshape(-1, 3)
if __name__ == "__main__":
    print("B. ROWS 100 WIDE. straightness on hidden videos as they stand | after the program: hidden videos, videos it saw, gaps placed")
    for s, a, m in ((17, 0, .15), (16, 2450, .3)):
        x = season(s)[0]
        for name, make in (("true order", lambda x, r: x), ("shuffled", shuffled), ("pieces", pieces)):
            out = []
            for seed in range(1, 2 if name == "true order" else 6):
                y = make(x, np.random.default_rng(seed)); n = len(y); hid = hidden(n); late = np.arange(n) >= a; g = fit(y, 100, None, hid, m=m)
                out.append((straight(y, np.zeros(n, int), 100, hid & late), straight(y, g, 100, hid & late), straight(y, g, 100, ~hid & late), g[-1] - g[a]))
            print(f"season {s} {name}:", "; ".join("%.2f | %.2f %.2f %d" % o for o in out), "| mean hidden %.2f" % np.mean([o[1] for o in out]), flush=True)
    print("C. KNOWN PICTURE, 100 x 60, with videos taken out at random")
    P = known(); np.save(TMP + "/known.npy", P); print("complete: straightness %.2f" % straight(P, np.zeros(len(P), int), 100, hidden(len(P))))
    for share, q, m, G in ((0, .03, .15, 1200), (.1, .03, .15, 1200), (.3, .03, .15, 3000), (.3, .15, .3, 3000)):
        for seed in range(1, 2 if share == 0 else 6):
            r = np.random.default_rng(seed); keep = np.sort(r.permutation(len(P))[:round(len(P) * (1 - share))]); y = P[keep]; n = len(y); true = keep - np.arange(n); hid = hidden(n)
            g = fit(y, 100, None, hid, G=G, q=q, m=m); d = abs(g - true); z = np.zeros(n, int)
            print(f"taken out {share:.0%}, settings q {q} m {m}, seed {seed}: missing {true[-1]} estimated {g[-1]} | within 1 place {(d <= 1).mean():.0%}, within 5 {(d <= 5).mean():.0%}, middle error {np.median(d):.0f}, largest {d.max()} | hidden score as left {straight(y, z, 100, hid):.2f}, with gaps placed {straight(y, g, 100, hid):.2f}, with the true gaps {straight(y, true, 100, hid):.2f}", flush=True)
