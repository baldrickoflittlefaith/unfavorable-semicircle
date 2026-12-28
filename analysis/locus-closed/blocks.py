"""Step 1 of CHECKS.txt: the chain worked whole and in blocks. Two made bodies with even errors (no video). Run: python3 blocks.py WORK"""
import sys; W_ = sys.argv[1]
from lists import made, W, H, np
import closed as cl, time
g = cl.Grid(6); st = cl.SET
for name in ("Q1", "Q2"):
    P, k, w, ins = made(name); r = np.random.default_rng(3); C = P / H; m = C.mean(1); d = C - m[:, None]; u = m[:, None] + .7 * d + r.normal(0, .28, (len(P), 1, 3)) + r.normal(0, .2, C.shape); blank = np.zeros(len(P), bool); res = {}
    for t in (100, 100): blank[r.integers(0, len(P) - 200) + np.arange(t)] = True      # two hidden runs as well
    for b in (g.NK, 100000, 7777):
        cl.BLOCK = b; t = time.time(); own, wd, ins2 = cl.solve(g, u, blank, 0, dict(st, rounds=2), say=lambda *a: None); print(f"{name}: {len(P)} squares, blocks of {b} edges: placed {(own >= 0).sum()}, right {(own == k).sum()}, {time.time() - t:.0f} s; table of the chain {(min(b, g.NK) + 1) * (2 * st['H'] + 1) * 8 / 1e6:.0f} MB", flush=True); res[b] = (own.copy(), wd.copy(), ins2.copy())
    a = res[g.NK]; print("   same squares, sides and grid corners as the whole:", [bool(all((x == y).all() for x, y in zip(a, res[b]))) for b in (100000, 7777)])
    own, wd = a[:2]; m = u.mean(1); dd = u - m[:, None]; rho = cl.density(g, m, blank); PP = np.stack([rho / 2] * 2, 1); V, N = cl.known(g, own, wd, m, dd, blank, st["shrink"]); S = np.array([st[x] for x in ("mid", "cor", "shrink", "free", "wild")]); q = [cl.count(g, PP, cl.expected(g, own), len(u), m, dd, blank, V, N, own, wd, S, st["H"], b) for b in (g.NK, 100000, 7777)]
    print("   largest difference of the chances:", [float(np.abs(q[0][0] - x[0]).max()) for x in q[1:]], "; same numbers:", [bool((q[0][1] == x[1]).all()) for x in q[1:]], flush=True)
