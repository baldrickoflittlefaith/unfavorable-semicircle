"3: every layer against the other pictures.   PY -B analysis/jalvinsach-whole/compare.py PHOTOS(sklearn/datasets/images) SAMPLES(matplotlib sample_data) plant|weak|all > .../compare_*.txt"
import sys, csv, time; sys.path.insert(0, "analysis/jalvinsach-whole")
from put_back2 import *
from scipy.fft import rfft2, irfft2, next_fast_len
from PIL import Image
Q = 4; e = np.load("analysis/jalvinsach-whole/shifts.npz")["s"]; TURN = ["as it is", "turned 90", "turned 180", "turned 270", "mirrored", "mirrored, turned 90", "mirrored, turned 180", "mirrored, turned 270"]
def cells(N, V):
    N, V = [np.pad(a, ((0, 3), (0, 0)))[:252].reshape(63, 4, 250, 4).sum((1, 3)) for a in (N, V)]; return N, V
def flat(a, w=None, s=12):
    "broad light off, 0 where nothing is known, spread 1"
    w = np.ones_like(a) if w is None else (w > 0).astype(float); d = (a - G(a * w, s) / np.maximum(G(w, s), 1e-3)) * w; d = G(d, .7); return (d / (np.sqrt((d * d).sum() / w.sum()) + 1e-9)).astype(np.float32)
def layers():
    b = lambda Z: np.stack([np.roll(z, -k) for z, k in zip(Z, e)]); L = {}
    def dens(N, V): n, v = cells(N, V); m = n.sum() / v.sum(); return flat(np.sqrt(G((n + m) / (v + 1), .7)), v)
    L["dots, rows put back"] = dens(b(X[0] + X[1]), b(X.sum(0))); L["dots as they stand"] = dens(X[0] + X[1], X.sum(0))
    gc = np.zeros((249, 1000)); gc[:, GRID] = 1; gc[:43] *= use[:43] >= 0; f = G(lit[1:] * gc, (4, 8)) / np.maximum(G(gc, (4, 8)), 1e-3); L["the grid"] = flat(cells(f, np.ones_like(f))[0] / 16)
    d, a = b(X[0]), b(X[0] + X[1]); f = G(d, (3, 5)) / np.maximum(G(a, (3, 5)), 1e-3); L["share of dim"] = flat(cells(f, np.ones_like(f))[0] / 16); return L
def view(a, w, edge):
    if edge: a = np.hypot(np.gradient(a)[0], np.gradient(a)[1])
    return a
SX = [2 ** (k / 4) for k in range(-4, 5)] + [2 ** 1.5, 4.]; SY = [2 ** (k / 4) for k in range(-4, 5)]
def resized(im, h, w): return np.asarray(Image.fromarray(im).resize((w, h), Image.BOX if h * w < im.size else Image.BILINEAR), np.float32)
def best(Ls, im):
    "highest score of one source (brightness, float32) over turns, sizes, two views; for each layer (score, view, turn, sx, sy, dy, dx, likeness, overlap)"
    out = [(-9,)] * len(Ls); done = {}
    for edge in (0, 1):
        for u in range(8):
            t = np.rot90(im[:, ::-1] if u > 3 else im, u % 4)
            for sy in SY:
                for sx in SX:
                    h, w = round(t.shape[0] * sy / Q), round(t.shape[1] * sx / Q)
                    if h < 8 or w < 8 or h > 520 or w > 1000: continue
                    s = flat(view(resized(np.ascontiguousarray(t), h, w), None, edge)); H1, W1 = next_fast_len(63 + h, real=True), next_fast_len(250 + w, real=True); fs, f2, f1 = rfft2(s, (H1, W1)), rfft2(s * s, (H1, W1)), None
                    dy = np.arange(H1); dy = np.where(dy < 63, dy, dy - H1); dx = np.arange(W1); dx = np.where(dx < 250, dx, dx - W1); ov = np.maximum(np.minimum(63, dy + h) - np.maximum(0, dy), 0)[:, None] * np.maximum(np.minimum(250, dx + w) - np.maximum(0, dx), 0)[None]; ok = ov >= min(63 * 250, h * w) / 4
                    k = (H1, W1)
                    if k not in done:
                        if len(done) > 60: done.clear()
                        done[k] = ([np.conj(rfft2(L, k)) for L in Ls], [np.conj(rfft2(L * L, k)) for L in Ls], np.conj(rfft2(np.ones((63, 250), np.float32), k)))
                    A, B, O1 = done[k]; f1 = rfft2(np.ones((h, w), np.float32), k); es = irfft2(f2 * O1, k)
                    for i in range(len(Ls)):       # the correlation gives place of the source's corner = -(shift): mirrored index
                        c = irfft2(fs * A[i], k); el = irfft2(f1 * B[i], k); R = c / np.sqrt(np.maximum(es, 1) * np.maximum(el, 1)); m = ov[(-np.arange(H1)) % H1][:, (-np.arange(W1)) % W1]; q = np.where(m >= min(63 * 250, h * w) / 4, R * np.sqrt(m), -9); j = int(q.argmax())
                        if q.flat[j] > out[i][0]: y, x = np.unravel_index(j, q.shape); y, x = (-y) % H1, (-x) % W1; y = y - H1 if y >= 63 else y; x = x - W1 if x >= 250 else x; out[i] = (float(q.flat[j]), edge, u, round(sx, 2), round(sy, 2), int(y), int(x), float(R.flat[j]), int(m.flat[j]))
    return out
def sources():
    Z = np.load("analysis/shared-sources/set.npz"); o = {}
    for k in Z.files:
        a = Z[k].astype(np.float32)
        if k.startswith("JALVINSACH") or min(a.shape[:2]) < 60 or k in ("GOLDEN", "SECOND"): continue
        m = a[..., 0] >= 0; y = np.where(m, a @ np.float32([.299, .587, .114]), 0); sm = G(y, 1.5) / np.maximum(G(m.astype(np.float32), 1.5), 1e-3); o[k] = np.where(m, y, sm).astype(np.float32)
    return o
def controls(ph, sa):
    o = {}
    for n, p in (("china", ph + "/china.jpg"), ("flower", ph + "/flower.jpg"), ("portrait", sa + "/grace_hopper.jpg"), ("wallpaper", sa + "/Minduka_Present_Blue_Pack.png")):
        im = Image.open(p).convert("L")
        for z in (250, 600): f = z / max(im.size); o[f"photo {n} {z}"] = np.asarray(im.resize((round(im.width * f), round(im.height * f)), Image.BOX), np.float32)
    g = np.random.default_rng(11); f = np.hypot(np.fft.fftfreq(400)[:, None], np.fft.fftfreq(400)[None]); f[0, 0] = 1
    for i, p in enumerate((1.8, 1.8, 1.8, 1.2, 1.2, 2.5, 2.5)): o[f"texture {i} ({p})"] = (np.fft.ifft2(np.fft.fft2(g.normal(size=(400, 400))) / f ** p).real * 50).astype(np.float32)
    y, x = np.mgrid[:400, :400]
    for i in range(6):       # arcs and rings, because the streak is a bent line
        c, r = g.uniform(-300, 700, 2), g.uniform(100, 700); o[f"arc {i}"] = (255 * np.exp(-((np.hypot(x - c[0], y - c[1]) - r) / g.uniform(3, 20)) ** 2) + 20 * g.random((400, 400))).astype(np.float32)
    return {k: v for k, v in o.items() if v.std() > 1}
def say(n, r): return f"{n}: score {r[0]:.1f}, likeness {r[7]:.2f} on {r[8]} cells, {'edges' if r[1] else 'brightness'}, {TURN[r[2]]}, {r[3]} x {r[4]}, at row {r[5]*Q}, column {r[6]*Q}"
if __name__ == "__main__":
    t0 = time.time(); g = np.random.default_rng(12); S = sources()
    if sys.argv[3] == "time": best(list(layers().values()), S["LOCK"]); print(time.time() - t0); sys.exit()
    if sys.argv[3] in ("plant", "weak"):
        # LOCK as the density of dots, with the streak's own map multiplied in
        n = np.stack([np.roll(z, -k) for z, k in zip(X[0] + X[1], e)]); v = np.stack([np.roll(z, -k) for z, k in zip(X.sum(0), e)]); far = np.abs(np.arange(1000)[None] - (-.0016 * rows ** 2 + 1.258 * rows + 75)[:, None]) < 110; env = np.where(far, G(n, (6, 8)) / np.maximum(G(v, (6, 8)), 1e-3) / .1, 1.)
        for sx, sy, st in ((4, 1, 1), (2, 1, 1), (1, 1, 1), (2, 2, 1)) if sys.argv[3] == "plant" else ((4, 1, .5), (4, 1, .25), (1, 1, .5), (1, 1, .25)):
            for u in (0, 5):
                t = S["LOCK"]; t = np.rot90(t[:, ::-1] if u > 3 else t, u % 4); a = resized(np.ascontiguousarray(t), round(250 * sy), round(250 * sx)); f = np.full((249, 1000), .1); y0 = 0 if sy == 1 else 100; x0 = 0 if sx == 4 else int(g.integers(300, 1000 - 250 * sx)); a = a[y0:y0 + 249]; f[:a.shape[0], x0:x0 + a.shape[1]] = .1 * (1 + st * (a / a.mean() - 1))
                N = g.random((249, 1000)) < np.clip(f * env, 0, .9); err = np.where(g.random(249) < .1, g.integers(-25, 26, 249), np.round(g.normal(0, 2, 249)).astype(int)); N = np.stack([np.roll(z, k) for z, k in zip(N, err)]).astype(float) * v.clip(0, 1); a, b = cells(N, v); m = a.sum() / b.sum(); L = flat(np.sqrt(G((a + m) / (b + 1), .7)), b); r = best([L], S["LOCK"])[0]
                right = r[2] == u and abs(np.log2(r[3] / sx)) < .3 and abs(np.log2(r[4] / sy)) < .3 and abs(r[6] * Q - x0) < 24; print(f"planted {sx} x {sy}, strength {st}, {TURN[u]}, column {x0}: {'FOUND in place' if right else 'not found'};", say("LOCK", r), flush=True)
        sys.exit()
    LL = layers(); nm = list(LL); Ls = list(LL.values()); p = []
    for L in Ls: k = g.permutation(25); p.append(L.reshape(63, 25, 10)[:, k].reshape(63, 250))       # columns moved round in blocks of 40 pixels
    T = []
    for kind, D in (("source", S), ("control", controls(*sys.argv[1:3]))):
        for n, im in D.items():
            r = best(Ls + (p if kind == "source" else []), im)
            for i in range(len(r)): T.append((kind if i < 4 else "columns moved", nm[i % 4], n, r[i])); print("|".join((T[-1][0], nm[i % 4])), "|", say(n, r[i]), flush=True)
    print("\nSUMMARY")
    for l in nm:
        q = {k: sorted([(r[0], n) for a, b, n, r in T if a == k and b == l], reverse=True) for k in ("source", "columns moved", "control")}; print(l); [print(f"   {k}: " + ", ".join(f"{n} {a:.1f}" for a, n in v[:5])) for k, v in q.items()]
