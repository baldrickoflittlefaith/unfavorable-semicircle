"""3 of CHECKS.txt: the pictures with today's placement and with the rule. nice PYTHON -B analysis/frame-rule/draw.py > analysis/frame-rule/draw.txt   (writes frame-rule-pictures.png, and clean-by-rule.png and brine-by-rule.png at one pixel each)"""
from core import *
from PIL import ImageDraw, ImageFont
def lay(x, k, N): g = np.full((N, 3), np.nan, np.float32); ok = (k >= 0) & (k < N); g[k[ok]] = x[ok]; h = np.isnan(g[:, 0]); i = np.maximum.accumulate(np.where(h, 0, np.arange(N))); return np.nan_to_num(g[i])
def even(n, F): return np.floor((np.arange(n) + .5) * float(Fr(F)) / 30).astype(int)
def tell(name, W, A, B, ka, kb):
    d = kb - ka; print(f"{name}: pixels that change place {100 * (d != 0).mean():.1f}%, by {sorted(zip(*np.unique(d, return_counts=True)), key=lambda q: -q[1])[:5]}"[:400].replace("np.int64(", "").replace("(", "").replace(")", ""))
    for t, g in (("before", A), ("after", B)):
        m = g.reshape(-1, W, 3).mean(2); e = np.abs(np.diff(m, axis=1)).mean(0); s = np.sort(e); print(f"   {t}: likeness of rows, lost pixels filled from the left {corr(g[:-W], g[W:]):.4f}; next rows but one {corr(g[:-2 * W], g[2 * W:]):.4f}; upright edges, mean of the 10 strongest columns over the middle one {s[-10:].mean() / np.median(e):.3f}; mean step between rows {np.abs(np.diff(m, axis=0)).mean():.3f} levels")
J = []
x = [rd(f"series/clean-{i}") for i in range(8)]; ka = even(31714, "31"); kb = np.r_[0, fast(32768, "31", OLD)]      # the doubled first frame lies on pixel 0 as well
A = np.concatenate([lay(q, ka, 32768) for q in x]); B = np.concatenate([lay(q, kb, 32768) for q in x]); tell("CLEAN", 512, A, B, ka, kb); J.append(("CLEAN, columns 1 to 256 of 512, rows 1 to 170", A.reshape(512, 512, 3)[:170, :256], B.reshape(512, 512, 3)[:170, :256])); Image.fromarray(B.reshape(512, 512, 3).astype(np.uint8)).save("analysis/frame-rule/clean-by-rule.png")
x = [rd(f"brine/{i}") for i in range(16)]; ka = even(5407, "111/2"); kb = fast(10000, "111/2", OLD); A = np.concatenate([lay(q, ka, 10000) for q in x]); B = np.concatenate([lay(q, kb, 10000) for q in x]); tell("BRINE", 1000, A, B, ka, kb)
Q = B22()[:160000]; print(f"   BRINE against the picture of 2022, all pixels, filled ones included: before {corr(A, Q):.4f}, after {corr(B, Q):.4f}"); J.append(("BRINE, columns 400 to 655 of 1,000, rows 1 to 160", A.reshape(160, 1000, 3)[:, 400:656], B.reshape(160, 1000, 3)[:, 400:656])); Image.fromarray(B.reshape(160, 1000, 3).astype(np.uint8)).save("analysis/frame-rule/brine-by-rule.png")
x = [rd(f"series/breadth-{i}") for i in range(2)]; n = np.arange(788571); ka = (102 * n + 414) // 90 - 6; kb = fast(893712, "34", OLD); print("BREADTH: frames whose place differs between the page's formula and the rule:", int((ka != kb).sum()), "of", len(n), "in each video; the last at frame", int(np.flatnonzero(ka != kb).max()))
A = np.concatenate([lay(q, ka, 893712) for q in x]); B = np.concatenate([lay(q, kb, 893712) for q in x]); tell("BREADTH", 1376, A, B, ka, kb); a, b = A.reshape(-1, 1376, 3), B.reshape(-1, 1376, 3); J.append(("BREADTH, columns 1 to 256 of 1,376, rows 1 to 160", a[:160, :256], b[:160, :256]))
f = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans.ttf", 20) if __import__("os").path.exists("/usr/share/fonts/TTF/DejaVuSans.ttf") else ImageFont.load_default(20); z = 3; H = sum(p[1].shape[0] * z + 76 for p in J) + 10; im = Image.new("RGB", (256 * z * 2 + 60, H), (12, 12, 12)); d = ImageDraw.Draw(im); y = 8
for t, a, b in J:
    d.text((20, y), t, font=f, fill=(225, 225, 225)); d.text((20, y + 28), "Before: today's placement", font=f, fill=(170, 170, 170)); d.text((40 + 256 * z, y + 28), "After: the rule", font=f, fill=(170, 170, 170))
    for q, X in ((a, 20), (b, 40 + 256 * z)): im.paste(Image.fromarray(np.clip(q * 1.3, 0, 255).astype(np.uint8)).resize((256 * z, q.shape[0] * z), 0), (X, y + 58))
    y += a.shape[0] * z + 76
im.save("analysis/frame-rule/frame-rule-pictures.png")
