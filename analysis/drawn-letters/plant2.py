"""PLANTED CONTROLS, the stricter count of change 11 (1.0 or more above the copies): words drawn into the project's pictures by this program, to learn what scan.py can see. Nothing here is found text.
   nice PY -B analysis/drawn-letters/plant2.py WORK PART(0 or 1) > .../plant2-PART.txt"""
import sys; sys.path.insert(0, "analysis/drawn-letters")
from scan import *
W = sys.argv[1]; P = pictures(W); g = np.random.default_rng(31 + int(sys.argv[2])); FO = [ImageFont.truetype(p, 48) for p in fonts()]
lim = {}
for r in csv.DictReader(open(HERE + "surrogates.tsv"), delimiter="\t"): k = r["picture"], int(r["reduced"]), int(r["window"]) // 4; lim[k] = max(lim.get(k, -99), float(r["both"]))
out = csv.writer(open(HERE + f"plant2-{sys.argv[2]}.tsv", "w"), delimiter="\t"); out.writerow("picture height contrast channels style found of".split())
CAPS, AMT = (5, 6, 8, 11, 16, 24, 40), (.35, 1.)
def found(o, box, f, n0):
    T = torch.from_numpy(o).permute(2, 0, 1).to(dev); y0, x0, y1, x1 = box
    for k in (1, 2, 4, 8):
        if min(T.shape[1:]) // k < 24 and k > 1: continue
        for wn, z in [(wn, z) for wn, v in both(shrink(T[None], k), f).items() for d, z in v]:
            z = z[:, 0].min(0)[0]; ys = torch.arange(z.shape[0], device=dev) * 4 * k; xs = torch.arange(z.shape[1], device=dev) * 4 * k; m = (ys < y1) & (ys + 8 * k > y0); n = (xs < x1) & (xs + 4 * wn * k > x0)
            if m.any() and n.any() and float(z[m][:, n].max()) > lim.get((n0, k, wn), 99) + 1: return True
    return False
for nn, (n, (a, fam)) in enumerate(P.items()):
    if nn % 2 != int(sys.argv[2]) or n.startswith(("UPRIGHT", "DUAL, points")): continue
    if n.startswith(("LANYARD, tenth", "UPRIGHT, frame ", "DUAL, points")) and n[-1] not in "0p" or n in ("GOLDEN, video", "JALVINSACH, as posted", "HARVEST"): continue
    a = a / 255; h, w = a.shape[:2]; f = fold(fam); grid = {}; TR = 10 if min(h, w) > 60 else 6
    for mode, ch, style in (("all colours, filled", (1, 1, 1), "fill"),):
        for cap in CAPS if mode[0] == "a" and style == "fill" else (6, 11, 24):
            if cap * 1.3 > h or cap * 3 > w: continue
            for am in AMT if mode[0] == "a" and style == "fill" else (.35, .75, 1.):
                hit = 0
                for _ in range(TR):
                    s = phrase(g)
                    while True:
                        t = draw(s, FO[g.integers(len(FO))], cap, 1., 0, style)
                        if t.shape[1] < .95 * w and t.shape[1] < 30 * cap or len(s) <= 3: break
                        s = s[:-1].strip()
                    t = t[:, :w]; th, tw = t.shape; y, x = int(g.integers(0, max(1, h - th))), int(g.integers(0, max(1, w - tw))); m = 48 if cap < 20 else 3 * cap; Y0, X0 = max(0, y - m), max(0, x - m); o = np.array(a[Y0:y + th + m, X0:x + tw + m]); dark = np.nanmean(o[y - Y0:y - Y0 + th, x - X0:x - X0 + tw]) < .5 if np.isfinite(o[y - Y0:y - Y0 + th, x - X0:x - X0 + tw]).any() else True
                    blend(o, t, y - Y0, x - X0, g, "replace", am, ch or np.eye(3)[g.integers(3)], False, 1 if dark else -1) if dark else blend(o, t, y - Y0, x - X0, g, "add", am, ch or np.eye(3)[g.integers(3)], False, -1)
                    hit += found(o, (y - Y0, x - X0, y - Y0 + th, x - X0 + tw), f, n)
                out.writerow([n, cap, am, mode.split(",")[0], style, hit, TR]); grid[mode, cap, am] = hit / TR
    print(f"{n:42s} found in 100, by height, at contrast 0.35 / 1: " + "  ".join(f"{c}: " + " / ".join("%3d" % (100 * grid["all colours, filled", c, am]) for am in AMT) for c in CAPS if ("all colours, filled", c, 1.) in grid), flush=True)
