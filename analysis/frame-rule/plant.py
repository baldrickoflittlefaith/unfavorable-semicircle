"""1 of CHECKS.txt: can the place of the losses be found again? nice PYTHON -B analysis/frame-rule/plant.py > analysis/frame-rule/plant.txt"""
from core import *
R = np.random.default_rng(7); noise = lambda x: np.clip(np.round(x + R.normal(0, 1.5, x.shape)), 0, 255).astype(np.float32)
Q = B22(); im = np.asarray(Image.open("analysis/brother-texture/brother-exact.png").convert("RGB")).astype(np.float32); im = im[::im.shape[0] // 512, ::im.shape[1] // 512].reshape(-1, 3); print("BROTHER's picture", im.shape, "likeness at 512", round(corr(im[:-512], im[512:]), 3))
def rings(n):
    e = np.cumsum(R.normal(0, 1.5, (n // 96 + 1, 2, 3)), 0) % 60 - 30; t = np.arange(17) * np.pi / 8; c, s = np.cos(t), np.sin(t)     # one edge for each ring, turned in 16 steps
    P = np.stack([e[:, None, :, 0] * c[None, :, None] - e[:, None, :, 1] * s[None, :, None], e[:, None, :, 0] * s[None, :, None] + e[:, None, :, 1] * c[None, :, None], np.repeat(e[:, None, :, 2], 17, 1)], -1) + 110
    f = np.stack([P[:, :-1, 0], P[:, :-1, 1], P[:, 1:, 1], P[:, 1:, 1], P[:, 1:, 0], P[:, :-1, 0]], 2); return f.reshape(-1, 3)[:n]
def run(name, films, F, W, period, take=None):
    c = cells(F, 0, 3.2); hit = 0; far = []; drop = {d: [] for d in (1, 2, 5, 10)}
    for t in range(20):
        i = R.integers(len(c) - 1); xs = [noise(f[place(int(len(f) * 30 / Fr(F)) - 4, F, c[i])]) for f in films]; v = np.array([V(xs, [place(len(x), F, e) for x in xs], W) for e in c]); b = int(v.argmax())
        o = (b - i + period // 2) % period - period // 2; hit += o == 0; far.append(int(o))
        for d in drop: drop[d] += [v[i] - v[j] for j in (i - d, i + d) if 0 <= j < len(c)]
    print(f"{name}: exact cell (modulo {period}) in {hit} of 20; cells off {far}; likeness lost by an error of " + ", ".join(f"{d} cells {np.mean(q):.4f} (least {min(q):.4f})" for d, q in drop.items()), flush=True)
run("as CLEAN (BROTHER's picture, 8 videos of 64 rows)", [im[i * 32768:(i + 1) * 32768] for i in range(8)], "31", 512, 30)
run("as BRINE (picture of 2022, 16 videos of 10 rows)", [Q[i * 10000:(i + 1) * 10000] for i in range(16)], "111/2", 1000, 20)
run("as BREADTH (rings, 200,000 corners)", [rings(200000)], "34", 96, 15)
