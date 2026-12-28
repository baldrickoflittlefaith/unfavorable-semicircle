"Marks 2, made pictures: unmoved, moved by up to 5, 10, 25, 60, and the rivals.   PY -B analysis/moved-rows/made.py > .../made.txt"
import sys; sys.path.insert(0, "analysis/moved-rows")
from engine import *
def clouds(g, h, w, p=1.8):
    f = np.hypot(np.fft.fftfreq(h)[:, None], np.fft.fftfreq(w)[None]); f[0, 0] = 1; q = np.fft.ifft2(np.fft.fft2(g.normal(size=(h, w))) / f ** p).real; return (q - q.mean()) / q.std()
def kinds(g, h=250, w=400):
    c = clouds(g, h, w); y, x = np.mgrid[:h, :w]; D = np.zeros((h, w, 3)); D[g.random((h, w)) < np.clip(.12 + .1 * c, 0, .9)] = 255
    s = np.stack([128 + 45 * c + g.normal(size=(h, w)) * 6] * 3, 2); l = np.zeros((h, w, 3))
    for _ in range(40): a, o, q = g.uniform(0, 3.14), g.uniform(-w, w), g.uniform(.7, 3); l[abs(np.cos(a) * x + np.sin(a) * y - o) < q] = g.integers(80, 256, 3)
    v = np.zeros((h, w, 3)); v[(x + y * .7).astype(int) % 23 < 5] = 200; v[g.random((h, w)) < .1] = 90
    e = np.repeat(g.normal(size=(h, 1, 3)), w, 1) * 40 + 128 + g.normal(size=(h, w, 3)) * 30; col = np.repeat(g.normal(size=(1, w, 3)), h, 0) * 20 + 128 + g.normal(size=(h, w, 3)) * 30
    E = np.zeros((h, w, 3)); E[g.random((h, w)) < np.where(clouds(g, h, w) > .3, .25, .03)] = 255
    return {"dots, faint": D, "dots, clear": E, "smooth": s, "lines": l, "slanted lines": v, "noise, rows of their own": e, "noise, columns": col}
if __name__ == "__main__":
    import time
    for sd in (1, 2):
        g = np.random.default_rng(sd)
        for n, a in kinds(g).items():
            t = time.time(); print(f"{n:26s} unmoved       ", line(test(a)), "%.0f s" % (time.time() - t), flush=True)
            if n[:5] == "noise": continue
            for M in (5, 10, 25, 60):
                d = g.integers(-M, M + 1, len(a)); o = test(move(a, d)); r = o[best(o)]; e = r["d"][0] - d; e = e - slow(e); print(f"{n:26s} moved up to {M:2d} ", line(o), "| within 2: %.2f" % np.mean(abs(e) <= 2), flush=True)
            f = a.reshape(-1, 3); k = np.sort(g.choice(len(f), len(f) - 83, replace=False)); q = f[k]; print(f"{n:26s} frames lost   ", line(test(q[:len(q) // 400 * 400].reshape(-1, 400, 3))), flush=True)
            print(f"{n:26s} width 1 wrong ", line(test(f[:len(f) // 399 * 399].reshape(-1, 399, 3))), flush=True)
