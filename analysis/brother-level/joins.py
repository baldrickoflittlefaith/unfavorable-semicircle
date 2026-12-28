"""Step 3: do edges of the remaining octagon belong together?   -> joins.txt"""
from common import *
log = open(OUT + "joins.txt", "w")
def say(*a): print(*a); print(*a, file=log, flush=True)
N, SQ = 200, np.sqrt(.5); T = np.arange(N) - (N - 1) / 2
def prof(p, r0, c0, d):
    """Edge with middle (r0, c0), d = direction of the outside normal in eighths of a turn (0 = up, clockwise). Read clockwise; outermost lines only. Cyclic."""
    a = d * np.pi / 4; nr, nc = -np.cos(a), np.sin(a); tr, tc = np.sin(a), np.cos(a)      # normal and clockwise direction
    out = np.zeros(N); depth = (0.5, 1.5) if d % 2 == 0 else (SQ / 2, SQ * 1.5, SQ * 2.5)
    for e in depth:
        x, y = r0 - nr * e + tr * T, c0 - nc * e + tc * T
        if d % 2 == 0: out += p[np.round(x).astype(int) % 512, np.round(y).astype(int) % 512]
        else:  # pixels of one line: every 1.414 pixels; take the nearest on that line
            u = np.round((y - x)).astype(int); v = np.round(x + y).astype(int); u0 = np.bincount(u - u.min()).argmax() + u.min(); v0 = np.bincount(v - v.min()).argmax() + v.min()
            if d in (3, 7): v = np.full(N, v0); u = u + (u + v) % 2
            else: u = np.full(N, u0); v = v + (u + v) % 2
            out += p[((v - u) // 2) % 512, ((u + v) // 2) % 512]
    return gaussian_filter1d(out / len(depth), 1)
SH = range(-80, 81)
def best(a, b):
    """a read clockwise against b read against the clock: likeness at all shifts."""
    z = []
    for s in SH:
        x, y = a[max(0, s):N + min(0, s)], b[max(0, -s):N + min(0, -s)]
        z.append(np.corrcoef(x, y)[0, 1] if x.std() > 1 and y.std() > 1 else 0)
    k = int(np.argmax(z)); return z[k], SH[k], z[80]
m = 255.5; ED = {"top": (-.5, m, 0), "right": (m, 511.5, 2), "bottom": (511.5, m, 4), "left": (m, -.5, 6)}
h = 361.5 / 2; ED |= {"cut upper right": (m - h, m + h, 1), "cut lower right": (m + h, m + h, 3), "cut lower left": (m + h, m - h, 5), "cut upper left": (m - h, m - h, 7)}
P = {k: prof(g, *v) for k, v in ED.items()}; rng = np.random.default_rng(4)
RND = {k: [prof(g, *(np.floor(rng.integers(0, 512, 2)) - .5), (2 * rng.integers(4) + k)) for _ in range(1000)] for k in (0, 1)}
for k, v in P.items(): say(f"{k}: brightness {v.mean():.1f}, spread {v.std():.1f}")
# control: cuts inside, joined again
for k in (0, 1):
    ok = near = 0; val = []
    for _ in range(40):
        r, c = rng.integers(0, 512, 2) - .5; d = 2 * rng.integers(4) + k; a, b = prof(g, r, c, d), prof(g, r, c, (d + 4) % 8)[::-1]; z, s, z0 = best(a, b)
        nul = max(best(a, x[::-1])[0] for x in RND[k][:1000]); ok += z > nul and abs(s) <= 2; near += abs(s) <= 2; val.append(z0)
    say(f"control, 40 {'slanted' if k else 'row or column'} cuts inside the picture joined again: at shift within 2: {near}; also above all 1,000 random lines: {ok} (32 asked); middle likeness at shift 0 {np.median(val):.2f}")
for n, (a, b) in {"left to right near the corner": ((511.5, -.5, 6), (511.5, 511.5, 2)), "top to bottom near the corner": ((-.5, 511.5, 0), (511.5, 511.5, 4))}.items():
    x, y = prof(g, *a), prof(g, *b)[::-1]; nul = [best(x, w[::-1])[0] for w in RND[0]]; z = best(x, y); say(f"known join, {n}: {z[0]:.3f} at shift {z[1]}; random lines highest {max(nul):.3f}, share as high {np.mean(np.array(nul) >= z[0]):.3f}")
res = []
names = list(P)
for i, a in enumerate(names):
    for b in names[i:]:
        for mir in (0, 1):
            if a == b and not mir: pass
            y = P[b] if mir else P[b][::-1]; z = best(P[a], y); nul = np.array([best(P[a], w[::-1])[0] for w in RND[ED[b][2] % 2]]); res.append(((nul >= z[0]).mean(), -z[0], a, b, mir, z[1], z[2], nul.max()))
res.sort(); say(f"pairs {len(res)}; above all 1,000 random lines: {sum(r[0] == 0 for r in res)}; expected by chance {len(res) / 1000:.2f}")
for r in res[:12]: say(f"  {r[2]} with {r[3]}{', mirrored' if r[4] else ''}: {-r[1]:.3f} at shift {r[5]}, random lines as high {r[0]:.3f} (highest {r[7]:.3f}); at shift 0 {r[6]:.3f}")
say("opposite edges:"); 
for r in res:
    if not r[4] and (r[2], r[3]) in (("top", "bottom"), ("right", "left"), ("cut upper right", "cut lower left"), ("cut lower right", "cut upper left")): say(f"  {r[2]} with {r[3]}: best {-r[1]:.3f} at shift {r[5]}, random as high {r[0]:.3f}; at shift 0 {r[6]:.3f}")
