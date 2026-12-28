"""F of CHECKS.txt: only the frame beside each loss. nice PYTHON -B analysis/frame-rule/fine.py > analysis/frame-rule/fine.txt"""
from core import *
def step(x, F, c1, c2, W):
    """for every frame whose pixel differs between the cells c1 and c2: log distance to its neighbours above and below, at place 2 less at place 1. Positive: c1 is better"""
    n = len(x); k1, k2 = place(n, F, c1), place(n, F, c2); out = []; m = 200                                    # the start is left out: there whole stretches move
    look = lambda k: dict(zip(k.tolist(), range(n))); d1, d2 = look(k1), look(k2)
    for f in m + np.flatnonzero(k1[m:] != k2[m:]):
        r = []
        for s in (-W, W):
            a, b = d1.get(int(k1[f]) + s), d2.get(int(k2[f]) + s)
            if a is not None and b is not None and a != b and abs(k1[f] - k2[f]) == 1: r.append(np.log(3 + np.linalg.norm(x[f] - x[b])) - np.log(3 + np.linalg.norm(x[f] - x[a])))
        if r: out.append((f, np.mean(r)))
    return np.array(out)
def table(name, xs, F, W, off=range(-4, 5)):
    c = cells(F, 0, 4); i = c.index(cell_of(OLD, F)); print(f"{name}: step between neighbouring cells; positive = the lower cell is better")
    for j in off:
        r = [step(x, F, c[i + j], c[i + j + 1], W) for x in xs]; g = []
        for q in r:
            if len(q): b = (q[:, 0] * float(Fr(F)) / 30 // (10 * W)).astype(int); g += [q[b == u, 1].mean() for u in np.unique(b)]
        g = np.array(g); print(f"   {float(c[i + j]):.3f} against {float(c[i + j + 1]):.3f}: {np.concatenate([q[:, 1] for q in r if len(q)]).mean():+.4f}, {g.mean() / (g.std(ddof=1) / len(g) ** .5):+.1f} standard errors ({sum(map(len, r))} frames, {len(g)} groups); by video " + " ".join(f"{q[:, 1].mean():+.3f}" if len(q) else "none" for q in r), flush=True)
if __name__ == "__main__":
    R = np.random.default_rng(7); im = np.asarray(Image.open("analysis/brother-texture/brother-exact.png").convert("RGB")).astype(np.float32); im = im[::im.shape[0] // 512, ::im.shape[1] // 512].reshape(-1, 3)
    table("KNOWN: BROTHER's picture sent as CLEAN, E = 2.1", [np.round(im[i * 32768:(i + 1) * 32768][place(31713, "31", cell_of(OLD, "31"))] + R.normal(0, 1.5, (31713, 3))).astype(np.float32) for i in range(8)], "31", 512)
    print("BRINE: not possible. Its row is 27 periods and one pixel, so the frame beside a loss never has a neighbour in both places; D decides there")
    cl = [rd(f"series/clean-{i}")[1:] for i in range(8)]; table("CLEAN, first frame taken off", cl, "31", 512)
    for W in range(508, 517): k = [place(len(x), "31", cell_of(OLD, "31")) for x in cl]; print(f"   CLEAN, likeness of pixels {W} apart: {V(cl, k, W):.4f}")
    print("   CLEAN, likeness of pixels 1 to 4 apart:", [round(V(cl, k, w), 3) for w in (1, 2, 3, 4)])
