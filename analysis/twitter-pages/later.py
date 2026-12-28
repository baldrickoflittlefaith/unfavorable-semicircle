#!/usr/bin/env python3
"""Sizes of the pictures of the second Twitter account: REVI, FMI, STRAND and SECOND, from the saved videos.
Run from the project folder, with numpy, Pillow and ffmpeg:  python3 -B analysis/twitter-pages/later.py WORK > analysis/twitter-pages/later.txt   (WORK: a temporary folder, for the colours that draw.py uses)
Colour of a frame = middle value over the picture area. Likeness = correlation, mean of three channels: 1 identical, 0 unrelated."""
import subprocess, sys, numpy as np
from PIL import Image
SAVED = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/"; COPY = "sources/web-finds/youtube-reuploads/"; OUT = "analysis/twitter-pages/"
def colours(p):
    w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip().strip(",").split(",")[:2])
    q = subprocess.Popen(["nice", "ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", p, "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE); out = []
    while len(b := q.stdout.read(w * h * 3)) == w * h * 3:
        f = np.frombuffer(b, np.uint8).reshape(h, w, 3); m = 0 if w == 50 else (w - 50) // 2; out.append(np.median(f[m:h - m, m:w - m].reshape(-1, 3), 0))
    return np.array(out)
def once(c, step=4):
    """Take out one frame in six, if there is a place in six that never brings a new colour."""
    d = np.abs(np.diff(c, axis=0)).max(1) > step; n = [int(d[(p - 1) % 6::6].sum()) for p in range(6)]; q = int(np.argmin(n))
    print(f"   {len(c)} frames, colour changes by place in six {n}", end="")
    keep = np.array([not (i and i % 6 == q) for i in range(len(c))]) if n[q] <= .01 * sum(n) else np.ones(len(c), bool); print(f"; {keep.sum()} pictures"); return c[keep]
def like(x, y):
    return float(np.mean([np.corrcoef(x[:, k], y[:, k])[0, 1] for k in range(3) if x[:, k].std() > .5 and y[:, k].std() > .5] or [0]))
def rows(c, lags): return {w: like(c[w:], c[:-w]) for w in lags}
def sheet(c, w, z, name, extra=None):
    n = -(-len(c) // w) * w; a = np.zeros((n, 3), np.uint8); a[:len(c)] = np.clip(c, 0, 255); im = Image.fromarray(a.reshape(-1, w, 3)); im = im.resize((im.width * z, im.height * z), 0); im.save(OUT + name); return im

print("REVI"); r = once(colours(SAVED + "♐REVI.mp4")); s = rows(r, range(2, 130)); up = {w: s[w] - (s[w - 1] + s[w + 1]) / 2 for w in range(8, 129)}
print("   neighbouring rows, how far each length stands above the two beside it:", [(w, round(up[w], 3), round(s[w], 3)) for w in sorted(up, key=up.get)[::-1][:6]]); print(f"   {len(r)} = 32 x 32: {len(r) == 1024}")
sheet(r, 32, 18, "revi-32.png")

print("FMI"); raw = [colours(SAVED + f"FMI series/♐FMI {i}.mp4") for i in range(16)]; f = [once(c) for c in raw]
def within(v, w): return like(np.concatenate([c[w:] for c in v]), np.concatenate([c[:-w] for c in v]))
s = {w: within(f, w) for w in range(8, 330)}; print("   pictures, pairs inside one video only; best:", [(w, round(s[w], 3)) for w in sorted(s, key=s.get)[::-1][:10]], "; 77, 78, 154, 155, 156:", [round(s[w], 3) for w in (77, 78, 154, 155, 156)])
s = {w: within(raw, w) for w in range(8, 330)}; print("   all frames, inside one video only; best:", [(w, round(s[w], 3)) for w in sorted(s, key=s.get)[::-1][:10]], "; 92, 93, 94, 185, 186, 187:", [round(s[w], 3) for w in (92, 93, 94, 185, 186, 187)])
print("   where does each video continue? Its first 186 frames against the end of the video before, by how many frames are missing between them")
for i in range(1, 16):
    a, b = raw[i - 1], raw[i]; t = {}
    for g in range(-20, 66):
        lag = 186 - g                       # frame j of b sits 186 frames after frame len(a) + j - lag of a, if g frames are lost
        j = np.arange(min(lag, 150, len(b))); k = len(a) + j - lag; ok = (k >= 0) & (k < len(a)); t[g] = like(b[j[ok]], a[k[ok]])
    g = max(t, key=t.get); print(f"   FMI {i - 1} ({len(a)} frames) to FMI {i}: best {g} ({t[g]:.2f}); none missing {t[0]:.2f}")

print("STRAND, copies of 0 and 1 on YouTube"); st = [once(colours(COPY + k + ".mp4")) for k in ("Zi-uLgHqHm0", "_rWvYAIGyHo")]
s = {w: within(st, w) for w in range(100, 1400)}; up = {w: s[w] - (s[w - 2] + s[w + 2]) / 2 for w in range(102, 1398)}; print("   best row lengths, inside one video:", [(w, round(s[w], 3)) for w in sorted(s, key=s.get)[::-1][:8]], "; sharpest:", [(w, round(up[w], 3), round(s[w], 3)) for w in sorted(up, key=up.get)[::-1][:8]])

print("SECOND, copies on YouTube"); se = {n: once(colours(COPY + k + ".mp4")) for n, k in ((737, "FC3TFXtwRKo"), (2054, "vOra5i8zTsE"), (2055, "ti-dVW442Q4"), (2057, "9tj_mZ8aAaE"), (2106, "r9Fsa2TjMXA"))}
for a, b in ((2054, 2055), (2055, 2057), (2054, 2057)):
    x, y = se[a], se[b]; t = {}
    for sh in range(-400, 401):
        lo, hi = max(0, sh), min(len(x), len(y) + sh)          # x[i] against y[i - sh]
        t[sh] = like(x[lo:hi], y[lo - sh:hi - sh])
    top = sorted(t, key=t.get)[::-1][:5]; print(f"   {a} against {b}, slid by:", [(k, round(t[k], 3)) for k in top], "; one row would then be", [(b - a) * 1800 - k for k in top[:1]], "or a fraction of it")
np.savez_compressed(sys.argv[1] + "/later.npz", revi=r, fmi=np.concatenate(raw), **{f"st{i}": c for i, c in enumerate(st)}, **{f"se{n}": c for n, c in se.items()})
