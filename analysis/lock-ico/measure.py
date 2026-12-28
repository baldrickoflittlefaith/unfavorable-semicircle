"""How well do the bytes of an icon explain LOCK's left channel, size by size? The measure and its marks are in CHECKS.txt.
  nice python3 -I -B analysis/lock-ico/measure.py LOCK.f32 [FILE.ico ...]      LOCK.f32: the sound, 48 kHz, two channels, 32-bit
Needs numpy and PIL. With no icon it prints the rivals (the 2015 iPhone picture resized by us) and the controls."""
import sys, io, struct, numpy as np
from PIL import Image
SIZES = (256, 192, 128, 96, 64, 48, 32, 24, 16); K = 12
PICTURE = "sources/community-wiki/docs/hearthstone-heroes-warcraft-2015-04-27.png"
RULES = {"nearest": 0, "box": 4, "bilinear": 2, "hamming": 5, "bicubic": 3, "lanczos": 1}
stride = lambda n: -(-n // 32) * 4
def places(start=58480):
    p, out = start, {}
    for i, n in enumerate(SIZES):
        out[n] = p
        if i < 8: m = SIZES[i + 1]; p += (n * n * 4 + 40 + m * stride(m)) * 32
    return out
def lay(im):                       # picture (n, n, RGBA) -> its bytes in the order in which LOCK plays them
    return np.asarray(im, float)[:, ::-1][..., [3, 0, 1, 2]].reshape(-1)
class Sound:
    def __init__(s, path): s.x = np.memmap(path, "<f4", "r").reshape(-1, 2); s.at = places()
    def bytes(s, n, pad=K): p = s.at[n]; return np.asarray(s.x[p - pad * 32:p + (n * n * 4 + pad) * 32, 0], float).reshape(-1, 32).mean(1)
def rows(n):                       # rows that count
    r = np.arange(n)
    if n == 256: t = (58480 + r * n * 128) / 48000; r = r[(t > 36) & (t < 94)]
    return r
def design(im):
    b = np.pad(lay(im), 2 * K); N = len(b) - 4 * K
    return np.stack([b[K + k:K + k + N] for k in range(2 * K + 1)] + [np.ones(N)], 1)
def folds(n):
    r = rows(n); g = np.repeat((r // 8 if n >= 32 else r // 4) % 2, n * 4); i = (r[:, None] * n * 4 + np.arange(n * 4)).ravel(); return i[g == 0], i[g == 1]
def score(snd, n, im, y=None):     # share explained on rows not fitted; squared error; total
    X = design(im); y = snd.bytes(n, 0) if y is None else y; a, b = folds(n); e = t = 0; half = []
    for f, h in ((a, b), (b, a)):
        w = np.linalg.lstsq(X[f], y[f], rcond=1e-8)[0]; d = y[h] - X[h] @ w; q = ((y[h] - y[h].mean()) ** 2).sum(); e += (d ** 2).sum(); t += q; half.append((d ** 2).sum() / q)
    return 1 - e / t, e, half
def joint(snd, ims):               # one filter for all sizes, each size weighted alike; error on rows not fitted
    F = {0: [[], []], 1: [[], []]}
    for n, im in ims.items():
        X = design(im); y = snd.bytes(n, 0); c = folds(n); s = y[np.r_[c]if 0 else np.concatenate(c)].std() * np.sqrt(sum(map(len, c)))
        for j in (0, 1): F[j][0].append(X[c[j]] / s); F[j][1].append((y[c[j]] - y[c[j]].mean()) / s)
    e = 0
    for j in (0, 1):
        w = np.linalg.lstsq(np.concatenate(F[j][0]), np.concatenate(F[j][1]), rcond=1e-8)[0]; e += ((np.concatenate(F[1 - j][1]) - np.concatenate(F[1 - j][0]) @ w) ** 2).sum()
    return 1 - e / len(ims)
def read_ico(path):                # every picture of an icon file, in file order: (size, bits, kind, RGBA)
    d = open(path, "rb").read(); z, k, c = struct.unpack("<HHH", d[:6]); assert (z, k) == (0, 1) and 0 < c < 100; out = []
    for i in range(c):
        w, h, _, _, _, bits, size, off = struct.unpack("<BBBBHHII", d[6 + 16 * i:22 + 16 * i]); q = d[off:off + size]
        if q[:4] == b"\x89PNG": im = Image.open(io.BytesIO(q)); out.append((im.size[0], bits, "PNG", np.asarray(im.convert("RGBA")), off)); continue
        hs, W, H, pl, bp, comp = struct.unpack("<IiiHHI", q[:20]); H //= 2
        if bp == 32 and W <= 1024 and len(q) >= hs + W * H * 4: a = np.frombuffer(q, "u1", W * H * 4, hs).reshape(H, W, 4)[::-1][..., [2, 1, 0, 3]]
        else: a = None
        out.append((W, bp, "raw", a, off))
    return out
if __name__ == "__main__":
    S = Sound(sys.argv[1])
    I = Image.open(PICTURE).convert("RGBA"); show = lambda t, d: print(f"{t:34}", *(f"{d[n]:7.3f}" if n in d else "      -" for n in SIZES), flush=True)
    print("share of the sound explained, on rows not fitted\n" + " " * 34, *(f"{n:7}" for n in SIZES), "  joint")
    if len(sys.argv) == 2:
        R = {k: {n: I.resize((n, n), v) for n in SIZES} for k, v in RULES.items()}
        for k in R: show("2015 picture, " + k, {n: score(S, n, R[k][n])[0] for n in SIZES}); print(" " * 34, "joint", round(joint(S, R[k]), 4))
        L = R["lanczos"]; show("upside down", {n: score(S, n, np.asarray(L[n])[::-1])[0] for n in SIZES})
        rng = np.random.default_rng(1)
        for n in SIZES:            # control A: put a known rendering in place of the icon, over the left-over noise
            y = S.bytes(n, 0); X = design(L[n]); w = np.linalg.lstsq(X, y, rcond=1e-8)[0]; noise = y - X @ w; f = X @ w + np.roll(noise, 4 * n * 3 + 1)
            r = {k: score(S, n, R[k][n], f)[1] for k in RULES}; m = min(r, key=r.get); print(f"control A, {n}: Lanczos planted; error of each rule against Lanczos:", {k: round(v / r['lanczos'], 3) for k, v in r.items()})
    for p in sys.argv[2:]:
        try: L = read_ico(p)
        except Exception as e: print(p.split("/")[-1], "not readable:", type(e).__name__); continue
        print("FILE", p.split("/")[-1], "|", " ".join(f"{a}:{b}:{c}" for a, b, c, *_ in L)); P = {a: im for a, b, c, im, *_ in L if a in SIZES and im is not None and im.shape[:2] == (a, a)}
        if P: show("  its own pictures", {n: score(S, n, P[n])[0] for n in P}); print("   joint over", len(P), "sizes:", round(joint(S, P), 4))
