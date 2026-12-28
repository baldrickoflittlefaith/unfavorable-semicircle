"""BRILL: test E and E2 of CHECKS.txt.   nice python3 -I brill_jpeg.py PROJECT"""
import sys, io, numpy as np
from PIL import Image
R = sys.argv[1]; D = R + "/sources/community-wiki/docs/"; f = D + "june_22_brill_composite.jpg"; J = Image.open(f); print("size", J.size, "| quantisation of brightness, first 8:", J.quantization[0][:8], "| colour:", J.quantization[1][:8])
def save(x, q, sub=2): b = io.BytesIO(); Image.fromarray(x).save(b, "JPEG", quality=q, subsampling=sub, progressive=True); return b.getvalue()
o = Image.open(io.BytesIO(save(np.zeros((16, 16, 3), np.uint8), 85))); print("the tables are those of quality 85 in the common library libjpeg:", o.quantization == J.quantization)
P = np.asarray(J.convert("RGB")); q = np.asarray(Image.open(D + "BRILL_composite.full.png")); B = q[..., :3].copy(); ok = q[..., 3] > 0; print("public BRILL rows", B.shape, "missing", int((~ok).sum()))
rms = lambda a, b: np.sqrt(((a.astype(float) - b) ** 2).mean()); mad = lambda a, b: np.abs(a.astype(float) - b).mean()
b = np.fromfile(R + "/viewer/composites/one-offs/brill-49999-long.rgb", np.uint8).reshape(-1, 3); i = np.floor(np.arange(len(b)) * 19 / 15 + 1 / 3 + 1e-6).astype(int); k = i < 30000; i, b = i[k], b[k]; V = np.zeros((30000, 3), np.uint8); kv = np.zeros(30000, bool); V[i] = b; kv[i] = 1; V, kv = V.reshape(30, 1000, 3), kv.reshape(30, 1000) & ok
X = B.copy(); X[~ok] = P[:30][~ok]                      # 105 gaps filled so that the blocks are whole; they are not scored
Y = np.concatenate([X, P[30:48]]); S = np.asarray(Image.open(io.BytesIO(save(Y, 85))).convert("RGB"))[:30]
w = np.zeros_like(ok); w[:16] = 1                       # whole 16 x 16 blocks of public pixels
for name, m in (("rows 0-29", ok), ("rows 0-15, whole blocks only", ok & w)):
    c, p, v = rms(S[m], B[m]), rms(P[:30][m], B[m]), rms(V[kv & m], B[kv & m]); print(f"E. {name}: c saved by us against the videos {c:.2f} | p posted against the videos {p:.2f} | v video against video {v:.2f} | p / sqrt(c2 + v2) = {p / np.hypot(c, v):.3f} | mean differences {mad(S[m], B[m]):.2f} {mad(P[:30][m], B[m]):.2f} {mad(V[kv & m], B[kv & m]):.2f}")
    print("    without saving, a picture made from BRILL 49999 differs from the BRILL videos by v; posted against our saved copy: rms %.2f" % rms(P[:30][m], S[m]))
C = np.array([[np.sqrt((1 if u == 0 else 2) / 8) * np.cos((2 * x + 1) * u * np.pi / 16) for x in range(8)] for u in range(8)])
zz = sorted(((a, b) for a in range(8) for b in range(8)), key=lambda t: (sum(t), t[0] if sum(t) % 2 else t[1]))[1:21]; qt = np.array(J.quantization[0]).reshape(8, 8) if len(J.quantization[0]) == 64 else None
QT = {t: J.quantization[0][n] for n, t in enumerate(sorted(((a, b) for a in range(8) for b in range(8)), key=lambda t: (sum(t), t[0] if sum(t) % 2 else t[1])))}
def score(data):   # coefficients of brightness, in steps of the last saving; regular gaps show as a peak in the spectrum of their histogram
    im = Image.open(io.BytesIO(data)); im.draft("YCbCr", im.size); y = np.asarray(im.convert("YCbCr") if im.mode != "YCbCr" else im)[..., 0].astype(float) - 128; H, W = (s // 8 * 8 for s in y.shape); bl = y[:H, :W].reshape(H // 8, 8, W // 8, 8).transpose(0, 2, 1, 3); c = C @ bl @ C.T; r = []
    for t in zz:
        k = np.rint(c[..., t[0], t[1]] / Q[t]).astype(int).ravel(); a = np.bincount(np.clip(k + 40, 0, 80), minlength=81).astype(float); a[40] = (a[39] + a[41]) / 2; s = a - np.convolve(np.pad(a, 3, "edge"), np.ones(7) / 7, "valid"); f = np.abs(np.fft.rfft(s, 1024))[205:]; r.append(f.max() / a.sum())   # periods of 5 steps or less
    return float(np.mean(r))
raw = J.quantization[0]; probe = Image.open(io.BytesIO(save(np.zeros((16, 16, 3), np.uint8), 85))).quantization[0]; std = np.array([16,11,10,16,24,40,51,61,12,12,14,19,26,58,60,55,14,13,16,24,40,57,69,56,14,17,22,29,51,87,80,62,18,22,37,56,68,109,103,77,24,35,55,64,81,104,113,92,49,64,78,87,103,121,120,101,72,92,95,98,112,100,103,99]).reshape(8, 8); qq = np.clip((std * 30 + 50) // 100, 1, 255); Q = {(a, b): int(qq[a, b]) for a in range(8) for b in range(8)}; print("quality-85 table agrees with the file:", sorted(raw) == sorted(qq.ravel().tolist()))
posted = score(open(f, "rb").read()); print("\nE2. SCORE OF REGULAR GAPS: posted %.4f" % posted); rng = np.random.default_rng(3); cuts = [(3, 5), (5, 3), (1, 6), (6, 1), (4, 4), (2, 7), (7, 2), (3, 3)]
def cut(d): return P[d[0]:d[0] + 992, d[1]:d[1] + 992]
s = [score(save(cut(d), 85)) for d in cuts]; print("  saved once at 85:             %.4f to %.4f" % (min(s), max(s)))
for a in (60, 70, 75, 80, 90, 92, 95):
    t = [score(save(np.asarray(Image.open(io.BytesIO(save(cut(d), a))).convert("RGB")), 85)) for d in cuts]; print("  saved at %d, then at 85:       %.4f to %.4f   %s" % (a, min(t), max(t), "separate from once" if min(t) > max(s) else "overlaps"))
