"""hull_index.py HULL.wav : the search index at HULL's start, two bytes a character. Marks: CHECKS.txt, step 1c"""
import sys, re; from box import *
R = 1829.7245; x, r = load(sys.argv[1]); t0 = 5480.85 / 44100; N = 1300; OK = set('0123456789":,{}[]truefals')
for par in (1, 0):
    best = None
    for d in np.arange(-3, 3.01, .1):
        K = np.full(N, np.nan); K[par:1230:2] = 0; b, e, q = Box(N).solve(grid(x, r, t0 + d / R, R, N), 1., 128., it=150, known=K, near=8.)
        if best is None or e.item() < best[0]: best = (e.item(), d, K)
    e, d, K = best; b, e, q = Box(N).solve(grid(x, r, t0 + d / R, R, N), 1., 128., it=1500, known=K, near=8.); v = b[0].cpu().numpy()[1 - par:1230:2]; s = "".join(chr(int(a)) if 32 <= a < 127 else "." for a in np.round(v)); f = np.abs(v - np.round(v))
    print("held places %d: start %+.2f, misfit %.2f, characters allowed %.1f%%, distance from whole numbers %.2f (chance .25)" % (par, d, e.item(), 100 * np.mean([c in OK for c in s]), np.median(f)))
    if par: print(s); n = [int(a) for a in re.findall(r"\d+", s)]; print("numbers", len(n), "steps of one between neighbours", sum(b - a == 1 for a, b in zip(n, n[1:]))); print("runs of letters:", sorted(set(re.findall("[A-Za-z]{3,}", s))))
