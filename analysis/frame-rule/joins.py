"""J of CHECKS.txt. nice PYTHON -B analysis/frame-rule/joins.py > analysis/frame-rule/joins.txt"""
from core import *
N = 32768; T = Fr(1024 * 30, 44100); half = Fr(1, 2)
print("CLEAN: frames for a film of 32,768 pictures, doubled first frame included; held: 31,714 in each of the 8 videos", [len(rd(f"series/clean-{i}")) for i in range(8)])
for t, E in (("ffmpeg 2.8 to 3.4, first frame doubled afterwards", OLD), ("today's ffmpeg, doubled afterwards", NEW("31")), ("ffmpeg 2.8 to 3.4, late film doubles and lowers at once", OLD + T - 1), ("YouTube's rule of LOCK, doubled afterwards", half), ("YouTube's rule of LOCK, late film doubles and lowers at once", half + T - 1)):
    n = len(fast(N, "31", E)) + 1; m = N
    while len(fast(m, "31", E)) + 1 < 31714: m += 1
    print(f"   {t} (E = {float(E):.3f}): {n} frames; a film of {m} pictures would give 31,714" + (" = HELD" if n == 31714 else ""))
print("sums for whole films: 8 x 32,768 =", 8 * N, "= 512 x 512; 16 x 10,000 = 160,000 = 1,000 x 160; BREADTH 2 x 893,712 =", 2 * 893712, "= 1,376 x", 2 * 893712 / 1376)
def joins(name, xs):
    k = fast(N, "31", OLD); r = []
    for s in range(-6, 7):
        A, B = [], []
        for x, y in zip(xs, xs[1:]):
            d = dict(zip((k + N + s).tolist(), range(len(k))))
            for f in np.flatnonzero(k >= N - 1024): 
                for w in (512, 1024):
                    b = d.get(int(k[f]) + w)
                    if b is not None: A.append(x[f]); B.append(y[b])
        r.append(corr(np.array(A), np.array(B)))
    print(f"{name}: likeness across the joins by shift -6 to 6:", " ".join(f"{v:.3f}" for v in r), f"| best {int(np.argmax(r)) - 6}; one standard error about {1 / len(A) ** .5:.3f} ({len(A)} pairs)")
im = np.asarray(Image.open("analysis/brother-texture/brother-exact.png").convert("RGB")).astype(np.float32); im = im[::im.shape[0] // 512, ::im.shape[1] // 512].reshape(-1, 3); k = fast(N, "31", OLD)
joins("KNOWN: BROTHER's picture", [im[i * N:(i + 1) * N][k] for i in range(8)]); joins("CLEAN", [rd(f"series/clean-{i}")[1:] for i in range(8)])
