"""The search in CHECKS.txt.  python3 -I search.py main PART OF   or   all PART OF   (PART from 0: splits the pairs between processes)
Writes work/main-PART.tsv or work/all-PART.tsv: one line per pair and score."""
import itertools, sys, time; from pathlib import Path
import numpy as np; from PIL import Image
H = Path(__file__).resolve().parent; Z = np.load(H / "work/pics.npz"); names = list(Z.files); SIZES = .4 * 1.05 ** np.arange(38); SIZES = SIZES[SIZES <= 2.51]
KINDS = ("bright", "edge"); GREY = {n: Z[n].astype(np.float32).mean(-1) for n in names}


def blur(a, s):
    r = int(3 * s + 1); k = np.exp(-np.arange(-r, r + 1) ** 2 / (2 * s * s)); k = (k / k.sum()).astype(np.float32)
    for _ in (0, 1): p = np.pad(a, ((r, r), (0, 0)), mode="edge"); a = sum(w * p[i:i + len(a)] for i, w in enumerate(k)).T
    return a


def small(a, L):
    """Longest side L pixels. Shrinking averages, enlarging interpolates."""
    s = L / max(a.shape); return np.asarray(Image.fromarray(a).resize((max(8, round(a.shape[1] * s)), max(8, round(a.shape[0] * s))), Image.BOX if s < 1 else Image.BILINEAR), np.float32)


def feats(a, L):
    a = small(a, L); b = np.sqrt(blur(a, 1)); e = np.sqrt(np.maximum(blur(a, 1.5), 0)); gy, gx = np.gradient(e); out = {}
    for k, v in (("bright", b), ("edge", np.hypot(gx, gy))): v = v - v.mean(); out[k] = (v / max(v.std(), 1e-6)).astype(np.float32)
    return out


def turn(a, o): a = np.rot90(a, o % 4); return a[:, ::-1] if o > 3 else a


def table(a): return np.pad(np.cumsum(np.cumsum(a.astype(np.float64), 0), 1), ((1, 0), (1, 0)))


def box(T, y0, y1, x0, x1): return T[y1][:, x1] - T[y0][:, x1] - T[y1][:, x0] + T[y0][:, x0]


def whole(A, B, fa, fb, N, least=.4):
    """Best score with B's corner at (dy, dx) in A's frame."""
    (h, w), (p, q) = A.shape, B.shape; dy, dx = np.arange(-p + 1, h), np.arange(-q + 1, w)
    c = np.fft.irfft2(fa * fb.conj(), (N, N))[np.ix_(dy % N, dx % N)]
    y0, y1, x0, x1 = np.maximum(dy, 0), np.minimum(dy + p, h), np.maximum(dx, 0), np.minimum(dx + q, w); n = (y1 - y0)[:, None] * (x1 - x0)[None]
    a, b = (y0, y1, x0, x1), (y0 - dy, y1 - dy, x0 - dx, x1 - dx); sa, sb = box(table(A), *a), box(table(B), *b)
    va, vb = np.maximum(box(table(A * A), *a) / n - (sa / n) ** 2, .25), np.maximum(box(table(B * B), *b) / n - (sb / n) ** 2, .25)
    m = min(h * w, p * q); s = np.where(n >= least * m, (c / n - sa * sb / n / n) / np.sqrt(va * vb) * np.sqrt(np.minimum(n / m, 1)), 0); return s, dy, dx


def pieces(A): h, w = A.shape; a, b = h // 2, w // 2; return [(y, x, a, b) for y in (0, (h - a) // 2, h - a) for x in (0, (w - b) // 2, w - b)]


def parts(A, B, fb, N):
    """Every piece of A inside B (never over its edge). Returns scores [piece, y, x] or None if the pieces are too big."""
    P = pieces(A); a, b = P[0][2:]; h, w = B.shape
    if a > h or b > w: return None
    T = np.zeros((9, N, N), np.float32); sd = []
    for i, (y, x, _, _) in enumerate(P): t = A[y:y + a, x:x + b]; sd.append(max(t.std(), .5)); T[i, :a, :b] = t - t.mean()
    c = np.fft.irfft2(np.fft.rfft2(T).conj() * fb, (N, N))[:, :h - a + 1, :w - b + 1]; y, x = np.arange(h - a + 1), np.arange(w - b + 1); n = a * b
    v = np.sqrt(np.maximum(box(table(B * B), y, y + a, x, x + b) / n - (box(table(B), y, y + a, x, x + b) / n) ** 2, .25))
    return c / n / v / np.array(sd)[:, None, None]


def pair(a, b, L, cache={}):
    """Best of the four scores. The place is B's centre in A's frame, as a share of A's longest side."""
    best = {}
    for s in SIZES:
        la, lb = L / np.sqrt(s), L * np.sqrt(s); N = int(np.ceil((la + lb + 2) / 32) * 32)
        for n, l in ((a, la), (b, lb)):
            if (n, l) not in cache:
                if len(cache) > 400: cache.clear()
                cache[n, l] = feats(GREY[n], l)
        FA, FB = cache[a, la] if (a, la) in cache else feats(GREY[a], la), cache[b, lb]
        for k in KINDS:
            A = FA[k]; fa = np.fft.rfft2(A, (N, N))
            for o in range(8):
                B = turn(FB[k], o); fb = np.fft.rfft2(B, (N, N)); S, dy, dx = whole(A, B, fa, fb, N); R = np.abs(S) if k == "bright" else S; j = np.unravel_index(R.argmax(), R.shape)
                if ("whole", k) not in best or R[j] > best["whole", k][0]: best["whole", k] = (R[j], s, o, (dx[j[1]] + B.shape[1] / 2) / la, (dy[j[0]] + B.shape[0] / 2) / la, np.sign(S[j]), "")
                for who, X, Y, f in (("first", A, B, fb), ("second", B, A, fa)):
                    S = parts(X, Y, f, N)
                    if S is None: continue
                    R = np.abs(S) if k == "bright" else S; i, y, x = np.unravel_index(R.argmax(), R.shape)
                    if ("parts", k) in best and R[i, y, x] <= best["parts", k][0]: continue
                    py, px = pieces(X)[i][:2]; cy, cx = (py - y + B.shape[0] / 2, px - x + B.shape[1] / 2) if who == "first" else (y - py + B.shape[0] / 2, x - px + B.shape[1] / 2)
                    best["parts", k] = (R[i, y, x], s, o, cx / la, cy / la, np.sign(S[i, y, x]), f"{who}:{i}")
    return best


if __name__ == "__main__":
    mode, part, of = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); ctl = [n for n in names if n not in ("LOCK", "LOCK-2022", "BROTHER") and not n.startswith("known")]
    if mode == "main":
        L = 110; P = [("BROTHER", "LOCK-2022"), ("BROTHER", "LOCK")] + [(m, c) for c in ctl for m in ("BROTHER", "LOCK-2022", "LOCK")] + [("LOCK-2022", "known RELOCK")] + [("known BRILL-2022", c) for c in ctl]
    else: L = 64; P = list(itertools.combinations([n for n in names if "/" not in n and not n.startswith("known") and n != "LOCK"], 2))
    t = time.time(); out = open(H / f"work/{mode}-{part}.tsv", "w")
    for i, (a, b) in enumerate(P[part::of]):
        for (w, k), r in pair(a, b, L).items(): print(a, b, w, k, *(f"{v:.4f}" for v in r[:2]), r[2], *(f"{v:.3f}" for v in r[3:5]), int(r[5]), r[6], sep="\t", file=out, flush=True)
        if i % 10 == 0: print(i, len(P[part::of]), round(time.time() - t), flush=True)
    print("done", round(time.time() - t))
