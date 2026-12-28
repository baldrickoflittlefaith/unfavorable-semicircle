"""rows8.py WORKDIR : 61460 as rows of 384 stereo values, with a pulse measured on JPEG 1's labels; picture or not (CHECKS.txt, part 1)"""
from lib8 import *
from PIL import Image
T = sys.argv[1] + "/"; d = noises(); K = 12
# --- pulse
def lay(x, v):
    n = len(v); X = np.lib.stride_tricks.sliding_window_view(x[:12600], n); X = X - X.mean(1, keepdims=True); u = v - v.mean(); r = X @ u / np.sqrt((X ** 2).sum(1) * (u @ u) + 1e-9); return int(r.argmax()), r.max()
old = np.load(R + "analysis/season15/ue4/firbase.npy"); q = {k: get(d, h)[1600:, 0] for k, h in ((1, "caf5ccfe"), (2, "d7eb3980"), (3, "06c77a84"))}; v = {1: U8[LAB], 2: alaw()[LAB], 3: alaw()[LAB]}
i, r0 = lay(q[1], np.convolve(v[1], old, "same")); y = q[1][i:i + len(LAB)]; M = np.stack([np.pad(v[1], K)[K - t:K - t + len(LAB)] for t in range(-K, K + 1)], 1)[K:-K]; M1 = np.c_[M, np.ones(len(M))]
G = np.diag(np.r_[np.ones(2 * K + 1), 0]) * .3; b = np.linalg.solve(M1.T @ M1 + G, M1.T @ (y[K:-K] - M @ old)); new = old + b[:-1]
t_ = np.arange(-12, 13); plain = np.sinc(.71 * t_) * .71 * np.hamming(25)
print("labels found at", i, "of JPEG 1; likeness", {n: [round(float(lay(q[j], np.convolve(v[j], h, "same"))[1]), 3) for j in (1, 2, 3)] for n, h in (("fitted now", new), ("fitted earlier", old), ("plain", plain))})
P = new if min(lay(q[j], np.convolve(v[j], new, "same"))[1] - lay(q[j], np.convolve(v[j], plain, "same"))[1] for j in (2, 3)) > 0 else plain; print("used:", "fitted" if P is new else "plain")
def restore(X, nsr=.03):
    out = []
    for c in X.T: N = len(c); H = np.fft.fft(np.roll(np.pad(P, (0, N - 25)), -12)); out.append(np.real(np.fft.ifft(np.fft.fft(c) * np.conj(H) / (abs(H) ** 2 + nsr))))
    return np.stack(out, 1)
def like(a, b): a = a - a.mean(); b = b - b.mean(); return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum()))
def measure(Z):
    """V and H(p) of rows x 768"""
    Z = Z - Z.mean(0); return like(Z[:-1], Z[1:]), {p: like(Z[:, :-p], Z[:, p:]) for p in (1, 2, 3, 4, 6, 8)}
A = get(d, "2f4171f0"); S = restore(A)[3409:58705]; np.save(T + "rows61460.npy", S)
for c in (0, 1):
    for h, Q in (("first half", S[:27648, c]), ("second", S[27648:, c])):
        a = {p: like(Q[:-p], Q[p:]) for p in range(200, 801)}; o = sorted(a, key=a.get)[::-1]; n = [p for p in o if p not in (384, 768)][0]; print("side", c, h, "best lengths", [(p, round(a[p], 3)) for p in o[:4]], "ratio %.2f" % (a[384] / a[n]))
rng = np.random.default_rng(8)
def through(Z): x = (Z.reshape(-1, 2) - 128) / 128.; return restore(code(np.r_[np.zeros((3409, 2)), x, np.zeros((4096, 2))], T + "p.m4a"))[3409:3409 + len(x)].reshape(-1, 768)
def deal(Z, base): V, H = measure(Z); G = {p: H[p] - base[p] for p in H}; p = max(G, key=G.get); return V, G, p, G[p] >= .5 * V
base = measure(through(rng.integers(0, 256, (144, 768)).astype(float)))[1]; print("random bytes, H:", {p: round(x, 3) for p, x in base.items()})
Z = S.reshape(144, 768)
for nm, z in (("61460 first half", Z[:72]), ("61460 second half", Z[72:]), ("61460 all", Z)): V, G, p, ok = deal(z, base); print(nm, "V %.3f" % V, "H", {k: round(x, 3) for k, x in G.items()}, "PASS" if ok else "no")
F = sorted(f for f in glob.glob(R + "sources/community-wiki/docs/*.jpg") if os.path.getsize(f) > 60000)[:12]; ok = {}
for f in F:
    im = Image.open(f).convert("RGB"); w, h = im.size
    for nm, wd, md in (("grey 768", 768, "L"), ("3 bytes 256", 256, "RGB"), ("4 bytes 192", 192, "RGBA"), ("2 bytes 384", 384, "565")):
        k = max(1, min(h, w * 144 // wd)); j = im.crop((0, (h - k) // 2, w, (h - k) // 2 + k)).resize((wd, 144)); a = np.asarray(j).astype(int)
        z = np.asarray(j.convert("L")) if md == "L" else a if md == "RGB" else np.dstack([a, np.full((144, wd), 255)]) if md == "RGBA" else np.dstack([((a[..., 1] >> 2 & 7) << 5 | a[..., 2] >> 3), (a[..., 0] & 248) | a[..., 1] >> 5])
        V, G, p, g = deal(through(z.reshape(144, 768).astype(float)), base); ok.setdefault(nm, []).append(g); print("  held", os.path.basename(f)[:12], nm, "V %.2f best H(%d) %.2f" % (V, p, G[p]), "PASS" if g else "no")
print("held pictures that pass:", {n: "%d of %d" % (sum(x), len(x)) for n, x in ok.items()})
for nm, make in (("random rows that repeat in part", 0), ("buzz whose shape drifts", 1)):
    g = []
    for _ in range(12):
        row = rng.normal(size=768); L = []
        for _ in range(144): row = .68 * row + .73 * rng.normal(size=768); L.append(row)
        L = np.array(L)
        if make: L = np.repeat(L[:, ::1], 1, 1); W = L.reshape(144, 384, 2); L = np.stack([np.apply_along_axis(lambda s: np.convolve(np.r_[s[-8:], s, s[:8]], np.hanning(9), "same")[8:-8], 1, W[..., c]) for c in (0, 1)], 2).reshape(144, 768); L = L / L.std()
        V, G, p, k = deal(through(np.clip(128 + 60 * L, 0, 255)), base); g.append((round(V, 2), p, round(G[p], 2), bool(k)))
    print("rival,", nm, sum(x[-1] for x in g), "of 12 pass; ", g[:3])
