"""Part G: the dots on the black frames. python3 -B analysis/locus-gaps/dots.py FOLDER_OF_NPZ FOLDER_WITH_THE_RAR'S_MP4S > analysis/locus-gaps/results/dots.txt
Reads up to 600 frames of each stretch from both versions, and draws analysis/locus-gaps/black-frames.png"""
import numpy as np, subprocess, glob, sys, os
from PIL import Image, ImageDraw, ImageFont
D, M = sys.argv[1:]; A = "archive-org/unfavorablesemicircle_201912/youtube2"; L = {}
f = lambda v, ver: glob.glob(f"{A}/*LOCUS {v}-*.webm")[0] if ver == "webm" else f"{M}/♐LOCUS {v}.mp4"
T = {(v, w): np.load(f"{D}/LOCUS-{v}.{w}.npz") for v in (0, 3, 4, 8, 10, 14, 15) for w in ("webm", "rar")}; T = {k: (z["t"], z["yuv"]) for k, z in T.items()}
def dark(s): return s[:, 0] < 40
def read(v, w, i, n):   # n frames from frame number i, found by exact time after a seek; checked against the full decode
    t, s = T[v, w]; p = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-threads", "1", "-ss", f"{t[i] - .012:.4f}", "-i", f(v, w), "-map", "0:v:0", "-frames:v", str(n), "-fps_mode", "passthrough", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], capture_output=True).stdout
    a = np.frombuffer(p, np.uint8).reshape(-1, 3750); assert len(a) == n and np.abs(a[:, :2500].mean(1) - s[i:i + n, 0]).max() < .01, (v, w, i); return a
dots = lambda a: np.abs(a[:, :2500].astype(int) - np.median(a[:, :2500], 1)[:, None]) > 20
def pair(v, i, n):   # the same moments in both versions
    tw, th = T[v, "webm"][0], T[v, "rar"][0]; h0 = np.abs(th - tw[i]).argmin(); h1 = np.abs(th - tw[i + n - 1]).argmin(); a = read(v, "webm", i, n); b = read(v, "rar", h0, h1 - h0 + 1); ia = np.array([np.abs(tw[i:i + n] - x).argmin() for x in th[h0:h1 + 1]]); assert np.abs(tw[i:i + n][ia] - th[h0:h1 + 1]).max() < .017; return a, b, ia
def share(x, y): return (x & y).sum() / max(x.sum(), 1)
R = {}; b0 = None
def test(name, v, i, n):
    a, b, ia = pair(v, i, n); da, db = dots(a), dots(b); x = da[ia]; k = np.arange(len(b)); m = 7
    print(f"  {name}: {n} VP8, {len(b)} H.264 frames; dots a frame {da.sum(1).mean():.1f} (H.264 {db.sum(1).mean():.1f}), frames with none {(da.sum(1) == 0).mean():.3f} | in both versions {share(x, db):.3f}, 7 frames apart {share(x[:-m], db[m:]):.3f} | next frame, VP8 {share(da[:-1], da[1:]):.3f}, 7 on {share(da[:-m], da[m:]):.3f} | middle Y {np.unique(np.median(a[:, :2500], 1)).tolist()[:6]}, Cb {np.unique(np.median(a[:, 2500:3125], 1)).tolist()[:6]}, Cr {np.unique(np.median(a[:, 3125:], 1)).tolist()[:6]} | samples of the VP8 frames at exactly 16,128,128: {((a == np.r_[np.full(2500, 16), np.full(1250, 128)]).mean()):.3f}; H.264 {((b == np.r_[np.full(2500, 16), np.full(1250, 128)]).mean()):.3f}")
def runs(v): b = dark(T[v, "webm"][1]); e = np.flatnonzero(np.diff(np.r_[0, b.astype(int), 0])); return e[::2], e[1::2]
for v in (3, 4, 8, 10, 14, 15):
    x, y = runs(v); j = np.argmax(y - x); R[v] = (x[j], y[j]); print("LOCUS", v); n = min(600, y[j] - x[j]); test("inside the run     ", v, x[j], n); test("coloured, before it", v, x[j] - 620, 600); test("coloured, after it ", v, y[j] + 20, 600)
print("WHOLE RUNS: share of frames whose middle Y, Cb, Cr are exactly 16, 128, 128")
for v, (i, j) in R.items(): a = read(v, "webm", i, j - i); h = np.abs(T[v, "rar"][0] - T[v, "webm"][0][i]).argmin(); h1 = np.abs(T[v, "rar"][0] - T[v, "webm"][0][j - 1]).argmin() + 1; b = read(v, "rar", h, h1 - h); e = lambda a: ((np.median(a[:, :2500], 1) == 16) & (np.median(a[:, 2500:3125], 1) == 128) & (np.median(a[:, 3125:], 1) == 128)).mean(); print(f"  LOCUS {v}: VP8 {e(a):.4f}, H.264 {e(b):.4f}; highest middle Y {np.median(a[:, :2500], 1).max():.0f} and {np.median(b[:, :2500], 1).max():.0f}")
print("SINGLE BLACK FRAMES against black frames of the run: dots a frame")
def singles(v, k=40):
    x, y = runs(v); o = x[(y - x) == 1]; o = o[(o > 1000)][:: len(o) // k][:k]; return np.stack([read(v, "webm", int(i), 1)[0] for i in o]), o
for v in (0, 3, 4, 8, 10, 14, 15): a, o = singles(v); print(f"  LOCUS {v}: 40 single black frames, dots a frame {dots(a).sum(1).mean():.1f}, frames with none {(dots(a).sum(1) == 0).mean():.2f}, middle Y {np.unique(np.median(a[:, :2500], 1)).tolist()}, exact black samples {(a == np.r_[np.full(2500, 16), np.full(1250, 128)]).mean():.3f}")
# picture: LOCUS 15, five moments, both versions (brightness only)
v = 15; i, j = R[v]; at = [i - 1, i, i + 60, i + 61, i + 150, j]; big = 150; can = Image.new("RGB", (110 + 6 * (big + 8), 60 + 2 * (big + 8)), "white"); d = ImageDraw.Draw(can); font = ImageFont.load_default(13)
def colour(b): y = np.clip((b[:2500].reshape(50, 50).astype(float) - 16) * 255 / 219, 0, 255).astype(np.uint8); up = lambda q: np.array(Image.fromarray(q.reshape(25, 25)).resize((50, 50), 0)); return Image.fromarray(np.stack([y, up(b[2500:3125]), up(b[3125:])], 2), "YCbCr").convert("RGB")
for c, k in enumerate(at):
    t = T[v, "webm"][0][k]; d.text((110 + c * (big + 8), 8), ["last color", "first black", "black", "next frame", "black", "first color"][c], fill="black", font=font); d.text((110 + c * (big + 8), 26), f"1:55:{t - 6900:06.3f}", fill="black", font=font)
    for r, w in enumerate(("webm", "rar")): q = int(np.abs(T[v, w][0] - t).argmin()); can.paste(colour(read(v, w, q, 1)[0]).resize((big, big), 0), (110 + c * (big + 8), 50 + r * (big + 8)))
d.text((6, 115), "VP8 copy", fill="black", font=font); d.text((6, 273), "H.264 copy", fill="black", font=font); can.save("analysis/locus-gaps/black-frames.png")
