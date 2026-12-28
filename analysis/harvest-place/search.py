"""python search.py LOW HIGH PART PARTS OUT : the blind search of CHECKS.txt in every cell (LOW to HIGH ground metres per panel pixel)."""
import sys, time
from scipy import fft as F
from lib import *
LO, HI = float(sys.argv[1]), float(sys.argv[2]); PART, PARTS = int(sys.argv[3]), int(sys.argv[4]); OUT = sys.argv[5]
D = 8; HALF = 50e3; RES0 = LO * 1.5
A = panel(); H, W = A["white"].shape; cy0, cx0 = (H - 1) / 2, (W - 1) / 2
def fields(sig, step):
    y, x = [v.ravel() for v in np.mgrid[step / 2 - .5:H:step, step / 2 - .5:W:step]]; r = {}
    for k in A: f = field(N.gaussian_filter(A[k], sig)); r[k] = N.map_coordinates(f.real, [y, x], order=1) + 1j * N.map_coordinates(f.imag, [y, x], order=1)
    return x - cx0, y - cy0, r
cx, cy, C = fields(10, D); fx, fy, Fi = fields(5, 4)
SIDE = dict(left=lambda x: x < 0, right=lambda x: x >= 0); OTHER = dict(left="right", right="left")
SC = LO * 1.08 ** np.arange(int(np.log(HI / LO) / np.log(1.08)) + 1); ANG = np.arange(0, 360, 6)
def place(x, y, a, m):
    "Panel offsets (x right, y down) to map offsets (x east, y south), both in panel pixels: mirrored if m, then turned by a, clockwise."
    x = -x if m else x; c, d = np.cos(np.radians(a)), np.sin(np.radians(a)); return c * x - d * y, d * x + c * y
def turnfield(v, a, m): return (np.conj(v) if m else v) * np.exp(2j * np.radians(a))
class Cell:
    def __init__(S, tag, lat, lon):
        k = 1 / np.cos(np.radians(lat)); X, Y = merc(lat, lon); S.w = water(X, Y, (HALF + 360 * HI) * k, RES0 * k, "r%g_%s" % (LO, tag)); S.n = len(S.w); S.mid = (S.n - 1) / 2; S.pyr = {1: S.w.astype(np.float32)}; S.cache = {}
    def smooth(S, sig, ext):
        "Water within ext metres of the middle, smoothed by sig metres, from copies reduced by powers of 2 while the smoothing stays 3 or more pixels wide. Returns map, its pixel in metres, its middle."
        f = 1
        while sig / (RES0 * f * 2) >= 3: f *= 2
        if f not in S.pyr: q = S.n // f * f; S.pyr[f] = S.w[:q, :q].reshape(q // f, f, q // f, f).mean((1, 3), dtype=np.float32)
        md = (S.mid - (f - 1) / 2) / f; o = max(0, int(md - (ext + 4 * sig) / (RES0 * f))); P = S.pyr[f][o:len(S.pyr[f]) - o, o:len(S.pyr[f]) - o]
        return N.gaussian_filter(P, sig / (RES0 * f)), RES0 * f, md - o
    def fine(S, s):
        z = round(np.log(s / LO) / np.log(1.08))
        if z not in S.cache: ss = LO * 1.08 ** z; b, rs, md = S.smooth(5 * ss, HALF + 400 * ss); f = field(b); S.cache[z] = f.real.copy(), f.imag.copy(), float((np.abs(f) ** 2).mean()), rs, md
        return S.cache[z]
    def score(S, q, u, s, a, m, dx, dy):
        "Likeness of map q of the panel over its points u; centre dx, dy metres east and south of the cell's."
        fm = S.fine(s); gx, gy = place(fx[u], fy[u], a, m); P = [fm[4] + (dy + gy * s) / fm[3], fm[4] + (dx + gx * s) / fm[3]]
        t = N.map_coordinates(fm[0], P, order=1) + 1j * N.map_coordinates(fm[1], P, order=1); v = turnfield(Fi[q][u], a, m)
        return float((np.conj(v) * t).real.sum() / np.sqrt(1e-9 + (np.abs(v) ** 2).sum() * max((np.abs(t) ** 2).sum(), fm[2] / 4 * u.sum())))
    def refine(S, q, u, s, a, m, dx, dy, rounds=6):
        p = [np.log(s), a, dx / s, dy / s]; now = S.score(q, u, s, a, m, dx, dy); st = [.04, 3., 6., 6.]
        for _ in range(rounds):                # every parameter in turn, then half the step
            for _ in range(2):
                for i in range(4):
                    for g in (-1, 1):
                        t = list(p); t[i] += g * st[i]; ss = np.exp(t[0]); z = S.score(q, u, ss, t[1], m, t[2] * ss, t[3] * ss)
                        if z > now: now, p = z, t
            st = [x / 2 for x in st]
        s = np.exp(p[0]); return now, s, p[1] % 360, m, p[2] * s, p[3] * s
def coarse(S):
    best = {(q, h): [] for q in A for h in SIDE}
    for s in SC:
        sm, rs, md = S.smooth(10 * s, HALF + 350 * s); m2 = int((HALF + 350 * s) / (s * D)); g = md + np.arange(-m2, m2 + 1) * s * D / rs
        # the gradient is taken on the smoothed map itself, then sampled
        f = field(sm); yy, xx = np.meshgrid(g, g, indexing="ij"); T = (N.map_coordinates(f.real, [yy, xx], order=1) + 1j * N.map_coordinates(f.imag, [yy, xx], order=1)).astype(np.complex64)
        M = len(g); E = (np.abs(T) ** 2).astype(np.float32); floor = E.mean() / 4; n = F.next_fast_len(M + 48); FT = F.fft2(T, (n, n)); FE = F.rfft2(E, (n, n)); lim = int(HALF / (s * D)); o = m2 - lim; span = 2 * lim + 1; cut = slice(o, o + span)
        for m in (0, 1):
            for a in ANG:
                gx, gy = place(cx, cy, a, m); ix, iy = np.rint(gx / D).astype(int) % n, np.rint(gy / D).astype(int) % n
                for h in SIDE:
                    u = SIDE[h](cx); j = iy[u] * n + ix[u]; msk = np.bincount(j, minlength=n * n).reshape(n, n).astype(np.float32)
                    den = np.sqrt(np.maximum(F.irfft2(FE * np.conj(F.rfft2(msk)), (n, n))[cut, cut], floor * u.sum()))
                    for q in A:
                        v = turnfield(C[q][u], a, m); t = np.bincount(j, v.real, n * n) + 1j * np.bincount(j, v.imag, n * n)
                        c = F.ifft2(FT * np.conj(F.fft2(t.reshape(n, n).astype(np.complex64))))[cut, cut].real / den / np.sqrt((np.abs(v) ** 2).sum() + 1e-9)
                        i = int(c.argmax()); best[q, h].append((float(c.flat[i]), s, a, m, (i % span - lim) * s * D, (i // span - lim) * s * D))
    return best
def same(r, t): d = abs(r[2] - t[2]); return abs(np.log(r[1] / t[1])) < .12 and min(d, 360 - d) < 9 and r[3] == t[3] and np.hypot(r[4] - t[4], r[5] - t[5]) < 24 * r[1]
def run(tag, lat, lon):
    S = Cell(tag, lat, lon); rows = []
    for (q, h), L in coarse(S).items():
        L.sort(reverse=True); sep = []
        for r in L:
            if len(sep) < 20 and not any(same(r, t) for t in sep): sep.append(r)
        u, v = SIDE[h](fx), SIDE[OTHER[h]](fx)
        for c0, *r in sep:
            now, s, a, m, dx, dy = S.refine(q, u, *r)
            held = max((S.score(q, v, s, a, m, dx + ex * s, dy + ey * s), ex, ey) for ex in range(-12, 13, 4) for ey in range(-12, 13, 4))
            rows.append((tag, q, h, c0, now, held[0], s, a, m, dx, dy, held[1], held[2]))
    os.remove("%s/cells/r%g_%s.bin" % (WORK, LO, tag)); return rows
if __name__ == "__main__":
    cells = [l.split("\t") for l in open(HERE + "/cells.tsv").read().split("\n")[1:] if l][PART::PARTS]
    done = {l.split("\t")[0] for l in open(OUT)} if os.path.exists(OUT) else set()
    for c in cells:
        if c[0] in done: continue
        t = time.time(); r = run(c[0], float(c[2]), float(c[3]))
        with open(OUT, "a") as f: f.write("".join("\t".join("%.6g" % x if isinstance(x, float) else str(x) for x in l) + "\n" for l in r))
        print(c[0], c[1], "S %.3f" % max(x[5] for x in r), "%.0f s" % (time.time() - t), flush=True)
