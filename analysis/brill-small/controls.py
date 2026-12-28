"""30 pictures of ours, enlarged in known ways or never.  python3 -B analysis/brill-small/controls.py WORKFOLDER   (the key goes to WORKFOLDER/key.tsv, which size.py does not read)"""
import io, subprocess, sys, numpy as np; sys.path.insert(0, "analysis/brill-small")
from model import *; from scipy.ndimage import gaussian_filter
W = sys.argv[1]; rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 11); key = []; pre = sys.argv[3] if len(sys.argv) > 3 else "c"
def cloud(n):
    a = sum(gaussian_filter(rng.standard_normal((n, n)), s) * s ** 1.2 for s in (1, 2, 4, 9, 20, 60)); a = (a - a.mean()) / a.std()
    y, x = np.mgrid[:n, :n]
    for _ in range(3): cy, cx, r = rng.uniform(0, n, 2).tolist() + [rng.uniform(20, 90)]; a[(y - cy) ** 2 + (x - cx) ** 2 < r * r] += rng.choice([-2, 2])
    for _ in range(4): p, q, c = rng.normal(size=3); a[abs(p * x + q * y + c * n / 3) < 2 * np.hypot(p, q)] += 1.5
    return a
def grey(a, n=20):
    q = np.quantile(a, np.linspace(0, 1, n + 1)[1:-1]); return np.sort(rng.choice(np.arange(5, 255), n, False))[np.digitize(a, q)].astype(np.uint8)
def rgb(a, tint=.25):
    n = len(a); t = [gaussian_filter(rng.standard_normal((n, n)), 40) for _ in range(2)]; t = [i / i.std() for i in t]; s = 38
    return np.clip(np.stack([128 + s * (a + tint * t[0]), 128 + s * a, 128 + s * (a + tint * t[1])], 2), 0, 255).astype(np.uint8)
def h264(x, crf):
    h, w = x.shape[:2]; r = subprocess.run(["ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-i", "-", "-frames:v", "1", "-c:v", "libx264", "-threads", "1", "-x264-params", "8x8dct=0:no-deblock=1", "-crf", str(crf), "-pix_fmt", "yuv420p", "-f", "h264", "-"], input=x.tobytes(), stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "h264", "-i", "-", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], input=r, stdout=subprocess.PIPE, check=True).stdout, np.uint8).reshape(h, w, 3)
def jpg(x, q):
    b = io.BytesIO(); Image.fromarray(x).save(b, "JPEG", quality=q); return np.asarray(Image.open(b).convert("RGB"))
kinds = ["jpeg"] * 12 + ["h264"] * 12 + ["none"] * 2 + ["jpeg0"] * 2 + ["h2640"] * 2; rng.shuffle(kinds)
for i, k in enumerate(kinds):
    x = rgb(cloud(1040)); q = 0
    if k.startswith("jpeg"): q = int(rng.integers(12, 40)); x = jpg(x, q)
    if k.startswith("h264"): q = int(rng.integers(34, 44)); x = h264(x, q)
    if k in ("jpeg", "h264"): w = int(rng.integers(400, 991)); h = min(w + int(rng.integers(-6, 7)), 1000); m = str(rng.choice(list(METHODS)))
    else: w = h = 1000; m = "none"
    oy, ox = rng.integers(0, 32, 2); x = x[oy:oy + h, ox:ox + w]
    if m != "none": x = np.asarray(Image.fromarray(x).resize((1000, 1000), METHODS[m]))
    y = grey(x @ np.array([.299, .587, .114]) + rng.uniform(0, 1e-3, (1000, 1000)))
    Image.fromarray(np.dstack([y] * 3)).save(f"{W}/{pre}{i:02d}.jpg", "JPEG", quality=85, subsampling=2)
    B = {"j": 8, "h": 4, "n": 0}[k[0]]; key.append((f"{pre}{i:02d}", k, q, w, h, B, m, (B - ox % B) % B if B else 0, (B - oy % B) % B if B else 0))
open(W + f"/{pre}-key.tsv", "w").write("name kind quality width height block method ox oy\n".replace(" ", "\t") + "".join("\t".join(map(str, r)) + "\n" for r in key))
