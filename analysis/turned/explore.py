"""LATER ADDITION 2 of CHECKS.txt, exploring only. nice PY -B analysis/turned/explore.py > analysis/turned/explore.txt    Pictures turned by this project."""
import sys; sys.path[:0] = ["analysis/turned"]
from measure import *; from pictures import pictures
from PIL import Image
P = pictures(); g = P["GOLDEN whole (2022)"]; X = {"BROTHER": P["BROTHER"], "GOLDEN top left": g[:376, :384], "RAPID": P["RAPID"]}
for n, a in X.items():
    D, G = curves(fill(a), 64, BANDS[64]); m = D.max(1); i = D.argmax(1); k = m >= 3; near = {t: int((k & (dist(i, t) <= 5)).sum()) for t in (0, 45, 90, 135)}; print(f"{n}: tiles with one clear direction (3 times the mean) {k.sum()} of {len(D)}; within 5 degrees of", near, "| elsewhere", int(k.sum()) - sum(near.values()), "(even: %.0f)" % (k.sum() * (1 - 44 / 180)))
print("RAPID: lean known from the page 0.9765 pixels a row = %.2f degrees" % np.rad2deg(np.arctan(1 / .9765)))
def twice(a, B=48, step=24):
    H, W = a.shape[:2]; z = gaussian_filter(a.max(2).astype(float), 1); out = []
    for mirror in (0, 1):
        q = z[:, ::-1] if mirror else z; m = np.array([[0.]]); F = np.fft.rfft2(q, (H + B, W + B)); F2 = np.fft.rfft2(q ** 2, (H + B, W + B)); one = np.zeros((H + B, W + B)); one[:B, :B] = 1; O_ = np.conj(np.fft.rfft2(one)); s = lambda f: np.fft.irfft2(f, (H + B, W + B))[:H - B + 1, :W - B + 1]
        mu = s(F * O_) / B ** 2; va = np.sqrt(np.maximum(s(F2 * O_) / B ** 2 - mu ** 2, 1.)); R = []
        for r in range(0, H - B + 1, step):
            for c in range(0, W - B + 1, step):
                b = z[r:r + B, c:c + B]
                if b.std() < 5: continue
                b = (b - b.mean()) / b.std(); p = np.zeros((H + B, W + B)); p[:B, :B] = b; v = s(F * np.conj(np.fft.rfft2(p))) / B ** 2 / va
                if not mirror: v[max(0, r - 12):r + 13, max(0, c - 12):c + 13] = -1
                y, x = np.unravel_index(v.argmax(), v.shape); R.append((v[y, x], r, c, y - r, x - c))
        out.append(R)
    lim = max(r[0] for r in out[1]); return lim, sorted([r for r in out[0] if r[0] > lim], reverse=True), len(out[0])
for n in ("BROTHER", "GOLDEN top left"):
    lim, hit, N = twice(X[n]); print(f"{n}: blocks of 48 that stand twice: {len(hit)} of {N} above {lim:.2f} (highest in the mirrored picture); best:", [(round(h[0], 2), "row %d column %d" % h[1:3], "move %d %d" % h[3:]) for h in hit[:4]])
    z = gaussian_filter(X[n].max(2).astype(float), 1); z -= z.mean()
    for nm, a, b in (("left and right", z[:, 0], z[:, -1]), ("top and bottom", z[0], z[-1])): c = np.array([np.corrcoef(a, np.roll(b, s))[0, 1] for s in range(len(a))]); print(f"   {nm}: likeness without a shift {c[0]:.2f}, rank {int((c > c[0]).sum()) + 1} of {len(c)}")
def level(a, ang, up, soft):
    "turns by ang degrees clockwise, whole picture kept, grey outside"
    H, W = a.shape[:2]; n = int(np.ceil(np.hypot(H, W))) * up; y, x = (np.mgrid[:n, :n] - (n - 1) / 2) / up; t = np.deg2rad(ang); X_ = x * np.cos(t) + y * np.sin(t) + (W - 1) / 2; Y = -x * np.sin(t) + y * np.cos(t) + (H - 1) / 2; ok = (X_ > -.5) & (X_ < W - .5) & (Y > -.5) & (Y < H - .5)
    s = np.stack([gaussian_filter(a[..., c].astype(float), .9) for c in range(3)], 2) * 1.6 if soft else a; o = np.full((n, n, 3), 70.); o[ok] = s[np.round(Y[ok]).astype(int), np.round(X_[ok]).astype(int)]; return Image.fromarray(np.clip(o, 0, 255).astype(np.uint8))
a = X["GOLDEN top left"]
for ang in (45, 135, 225, 315):
    for soft in (0, 1): level(a, ang, 2, soft).save(f"analysis/turned/golden-top-left-turned-{ang}{'-soft' if soft else ''}.png", optimize=True)
q = level(a, 45, 1, 1); print("GOLDEN top left levelled for viewing:", q.size, "sides 376 x 384 pixels, standing on a corner")
D, G = curves(np.asarray(q).astype(float)[140:404, 140:404], 64, BANDS[64]); print("   check, middle of the turned picture, strongest at", [i for i in sorted(peaks(D.mean(0)), key=lambda i: -D.mean(0)[i])][:3])
# RAPID with the lean of its background taken out, whole pixels, for viewing
r = X["RAPID"]; Image.fromarray(np.stack([np.roll(r[y], round(.9765 * y), 0) for y in range(500)]).astype(np.uint8)).resize((1000, 1000), 0).save("analysis/turned/rapid-lean-out.png", optimize=True)
