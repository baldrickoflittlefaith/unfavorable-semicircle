"""Makes the control pictures and sends them through a video like PER's.   python -B made.py PHOTOS OUT.npz ["-crf 23" [8]]   (first encoding, smallest spacing of the grid; without OUT: trials of the first encoding)
PHOTOS: folders with china.jpg, flower.jpg (scikit-learn) and grace_hopper.jpg (matplotlib), joined by a colon. OUT: 256 brightness values a picture, before and after the video, with kind and settings."""
import sys, subprocess, numpy as np
from pathlib import Path; from PIL import Image; from scipy.ndimage import gaussian_filter
from models import axis, basis, X
VIDEO = next(Path(__file__).resolve().parents[2].glob("one-offs/first-channel/*PER-Wb0rAQYhVSY.mp4")); QP1, QP = "-b:v 20k", "-qp 17"
def planes(cmd, data=None):
    b = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin" if data is None else "-y", "-v", "error", "-threads", "1", *cmd, "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], input=data, stdout=subprocess.PIPE, **({"stdin": subprocess.DEVNULL} if data is None else {})).stdout, np.uint8).reshape(-1, 384); return b
def filled(b): return b[[46 + 46 * k for k in range(9)]].astype(float)
def film(y, u, v):
    "16 x 16 brightness, 8 x 8 colors -> 461 frames as in PER, encoded and decoded; the average of the filled frames, and the size in kbit/s"
    loop = []
    for t in range(46):
        k = 0 if t < 3 else min(16, (t - 3) // 3 + 1) if t < 45 else 16; f = np.full(384, 128.); f[:256] = 235; F = f[:256].reshape(16, 16); U = f[256:320].reshape(8, 8); V = f[320:].reshape(8, 8)
        for q in range(k): a, b = divmod(q, 4); F[a * 4:a * 4 + 4, b * 4:b * 4 + 4] = y[a * 4:a * 4 + 4, b * 4:b * 4 + 4]; U[a * 2:a * 2 + 2, b * 2:b * 2 + 2] = u[a * 2:a * 2 + 2, b * 2:b * 2 + 2]; V[a * 2:a * 2 + 2, b * 2:b * 2 + 2] = v[a * 2:a * 2 + 2, b * 2:b * 2 + 2]
        loop.append(f)
    loop = np.clip(np.round(loop), 0, 255).astype(np.uint8); m = np.concatenate([loop[:1]] + [loop] * 10)[:461]
    for q, g, w in ((QP1, "250", "high"), (QP, "150", "baseline")):      # the upload, then YouTube's copy
        e = subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", "16x16", "-r", "30", "-i", "-", "-threads", "1", "-c:v", "libx264", "-profile:v", w, *q.split(), "-g", g, "-f", "h264", "-"], input=m.tobytes(), stdout=subprocess.PIPE).stdout
        m = planes(["-f", "h264", "-i", "-"], e)
    return m, len(e) * 8 / 461 * 30 / 1000
def colors(y): z = (235 - y.reshape(8, 2, 8, 2).mean((1, 3))) / 145; return 128 + 9 * z, 128 + 14 * z     # a ramp from white to purple
def unit(r, n): a = r.uniform(0, 2 * np.pi, n); return np.cos(a), np.sin(a)
def grid(r, lo, hi):
    if r.random() < .5: s = r.choice([v for v in (8 / 3, 3.2, 4, 16 / 3, 8, 16) if lo <= v <= hi]); return s, 0., 0.
    s = r.uniform(lo, hi); return s, r.uniform(0, s), r.uniform(0, s)
def draw(kind, r, photos, lo=4, hi=8):
    s, oy, ox = grid(r, lo, hi)
    if kind in ("one octave", "octaves"):
        y = 0
        for o in range(1 if kind == "one octave" else r.integers(2, 5)):
            t = s / 2 ** o
            if t < .5: break
            w = FADES[int(r.integers(2))] if o == 0 else w; Wy, Dy = axis(t, oy, w); Wx, Dx = axis(t, ox, w); B = np.concatenate([np.kron(Wy, Dx), np.kron(Dy, Wx)], 1); gx, gy = unit(r, B.shape[1] // 2); y = y + B @ np.r_[gx, gy] / 2 ** o
    elif kind == "slice":
        w = FADES[int(r.integers(2))]; z = r.random(); wz = {"cubic": z * z * (3 - 2 * z), "quintic": z ** 3 * (z * (6 * z - 15) + 10)}[w]; B = basis("slice-" + w, s, oy, ox); n = B.shape[1] // 3; g = r.normal(size=(2, 3, n)); g /= np.sqrt((g ** 2).sum(1, keepdims=True))
        c = (1 - wz) * g[0] + wz * g[1]; c[2] = (1 - wz) * g[0, 2] * z + wz * g[1, 2] * (z - 1); y = B @ c.ravel()
    elif kind in ("value", "bilinear", "bicubic"):
        w = {"value": ["cubic", "quintic", "cosine"], "bilinear": ["line"], "bicubic": ["catmull", "bspline"]}[kind]; B = basis(kind + "-" + w[int(r.integers(len(w)))], s, oy, ox); y = B @ r.random(B.shape[1])
    elif kind == "cosines": k = int(r.integers(18, 51) if lo < 8 else r.integers(4, 19)); B = basis("cosines-", k, 0, 0); y = B[:, 1:] @ r.normal(size=k - 1); s = k
    else:
        p = photos[int(r.integers(len(photos)))]; n = int(r.integers(48, min(p.shape) + 1)); a, b = r.integers(p.shape[0] - n + 1), r.integers(p.shape[1] - n + 1); y = gaussian_filter(np.asarray(Image.fromarray(p[a:a + n, b:b + n]).resize((16, 16), Image.BOX), float), r.uniform(1, 2)).ravel(); s = n
    y = (y - y.min()) / np.ptp(y); return (90 + 145 * y).reshape(16, 16), (s, oy, ox)
FADES = ["cubic", "quintic"]; KINDS = ["one octave", "octaves", "slice", "value", "bilinear", "bicubic", "cosines", "photo"]
if __name__ == "__main__":
    ph = [np.asarray(Image.open(p).convert("L"), np.float32) for d in sys.argv[1].split(":") for p in sorted(Path(d).glob("*.jpg")) if p.name in ("china.jpg", "flower.jpg", "grace_hopper.jpg")]; assert len(ph) == 3
    p = filled(planes(["-i", str(VIDEO)])); L = p[:, :256]; print("PER: spread between the nine loops %.2f levels, 4.9 kbit/s" % L.std(0).mean()); out = {"per": L.mean(0), "per_all": p}
    r = np.random.default_rng(20261225)
    QP1 = sys.argv[3] if len(sys.argv) > 3 else QP1; LO = float(sys.argv[4]) if len(sys.argv) > 4 else 4      # smallest spacing of the first grid; the largest is twice as much
    if len(sys.argv) < 3:
        for QP1 in ("-crf 18", "-crf 23", "-crf 28", "-b:v 12k", "-b:v 16k", "-b:v 20k", "-b:v 24k"):
            q = np.random.default_rng(5)
            for k in ("one octave", "bilinear"): y, _ = draw(k, q, ph); b, z = film(y, *colors(y)); a = filled(b)[:, :256]; print("quantizers", QP1, QP, k, "%.1f kbit/s, spread %.2f, error of the average %.2f" % (z, a.std(0).mean(), np.sqrt(np.mean((a.mean(0) - y.ravel()) ** 2))))
        sys.exit()
    A, B, K, S = [], [], [], []; sp, rate = [], []
    for k in KINDS + ["fine"] * (LO == 4):
        for i in range(120):
            y, s = draw(*((k, r, ph, LO, 2 * LO) if k != "fine" else ("one octave", r, ph, 2.5, 4))); b, z = film(y, *colors(y)); f = filled(b)[:, :256]; A.append(y.ravel()); B.append(f.mean(0)); K.append(k); S.append(s); sp.append(f.std(0).mean()); rate.append(z)
    A, B = np.array(A), np.array(B); print("made pictures: kbit/s middle %.1f, spread between loops middle %.2f" % (np.median(rate), np.median(sp))); K = np.array(K)
    d = lambda y: np.sqrt((np.diff(y.reshape(-1, 16, 16), axis=2) ** 2).mean((1, 2)) / 2 + (np.diff(y.reshape(-1, 16, 16), axis=1) ** 2).mean((1, 2)) / 2) / y.std(1)
    print("step between neighbors / spread of the picture: PER %.3f" % d(out["per"][None])[0])
    for k in dict.fromkeys(K): q = K == k; print("  %-11s step %.3f (%.3f to %.3f), change made by the video %.2f levels" % (k, np.median(d(B[q])), *np.quantile(d(B[q]), [.05, .95]), np.sqrt(np.mean((A[q] - B[q]) ** 2))))
    np.savez(sys.argv[2], before=A, after=B, kind=K, setting=np.array(S), **out)
