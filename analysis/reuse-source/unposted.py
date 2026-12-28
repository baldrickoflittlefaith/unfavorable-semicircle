"""unposted.py: HARVEST's pixels at places where a DEPTH post failed before HARVEST went up. Could they have been guessed from the pixels around them? Run from the project folder."""
import json, re, numpy as np
from PIL import Image
t = np.asarray(Image.open("sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png").convert("RGBA")).astype(int)
h = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8)[:750*700*3].reshape(700, 750, 3).astype(int)[:172][:, ((np.arange(700)+.5)*750/700).astype(int)]
END = 13976; ok = t[..., 3] > 0; clip = np.arange(172*700).reshape(172, 700)//4
have = np.zeros(43000, bool); have[clip[ok]] = True
F = [n for n in range(1, END) if not have[n]]; P = [n for n in range(1, END) if have[n] and have[n-1] and have[n+1]]
print("DEPTH numbers up to %d without a picture: %d. Pixels: %d" % (END, len(F), 4*len(F)))
def pred(n, k):
    "what a guesser would have for pixel k of clip n: the nearest known pixels left, right, above, below, all public before October 2016"
    y, x = divmod(4*n+k, 700); out = []
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        u, v = x+dx, y+dy
        while 0 <= u < 700 and 0 <= v < 172 and (clip[v, u] > END or clip[v, u] == n or not have[clip[v, u]]) and abs(u-x)+abs(v-y) < 6: u, v = u+dx, v+dy
        if 0 <= u < 700 and 0 <= v < 172 and clip[v, u] <= END and clip[v, u] != n and have[clip[v, u]]: out.append(t[v, u, :3])
    return y, x, np.array(out)
def score(S):
    E = []; B = []; I = []
    for n in S:
        for k in range(4):
            y, x, q = pred(n, k)
            if len(q) < 2: continue
            a = h[y, x]; d = abs(q-a).max(1); B.append(d.min()); E.append(abs(np.median(q, 0)-a).max()); I.append(q.std(0).max() > 20)
    return np.array(E), np.array(B), np.array(I)
rng = np.random.default_rng(1); f = score(F); C = [score(rng.choice(P, len(F), replace=False)) for _ in range(300)]
for nm, g in (("all places", lambda s: np.ones(len(s[0]), bool)), ("places where the neighbours differ", lambda s: s[2])):
    a = lambda s: (np.median(s[0][g(s)]), s[0][g(s)].mean(), (s[0][g(s)] <= 12).mean(), (s[1][g(s)] <= 12).mean())
    c = np.array([a(s) for s in C]); v = a(f); print(nm, "|", g(f).sum(), "pixels at failed posts")
    for j, w in enumerate(("error of the neighbours' middle value, median", "same, mean", "share within 12 levels of that value", "share within 12 levels of any one neighbour")):
        print("   %-48s failed %.3f | posted places, 300 draws: middle %.3f, 95%% %.3f to %.3f" % (w, v[j], np.median(c[:, j]), *np.percentile(c[:, j], [2.5, 97.5])))
