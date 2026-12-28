"""step_size.py: mean size of the colour step at each place in six, whole video, for every long video at 30 a second -> step_size.txt
1.00 is the video's own middle place. A clean 25-to-30 change gives one place near 0. A video that lost one picture in six and then had one in six
repeated (30 to 25 to 30) gives one low place and one high one. Pieces: in how many tenths of the video the same place is lowest / highest.
Then: does ROOT move when LOCUS moves? Correlation of their steps, frame by frame, with shifts of up to 300 frames as the comparison.
Run: nice python3 -I analysis/file-habits/step_size.py"""
import glob, os
import numpy as np
C = "viewer/composites/"; out = open("analysis/file-habits/step_size.txt", "w")
def load(p): return np.fromfile(p, np.uint8).reshape(-1, 3).astype(np.float32)
def steps(x): return np.minimum(np.abs(np.diff(x, axis=0)).sum(1), 24)
for p in sorted(glob.glob(C + "series/*.rgb")) + sorted(glob.glob(C + "one-offs/*.rgb")):
    n = os.path.basename(p)[:-4]
    if n in ("neo", "harvest", "n-brill", "max-tend", "holdout", "reset-strange-yd", "sqen", "resqen", "lanyard", "ddr-done", "quot", "nameless", "brill-49999-short") or n.startswith("or-"): continue
    x = load(p)
    if len(x) < 5000: continue
    s = steps(x); k = np.arange(1, len(x)) % 6; q = np.arange(len(s)) * 10 // len(s)
    m = np.array([[s[(q == a) & (k == b)].mean() for b in range(6)] for a in range(10)]); t = np.array([s[k == b].mean() for b in range(6)]); md = np.median(t)
    if md == 0: continue
    print(f"{n:16s} {len(x):8d} | " + " ".join("%5.2f" % v for v in t / md) + f" | low {t.argmin()} {(m.argmin(1) == t.argmin()).sum():2d}/10 | high {t.argmax()} {(m.argmax(1) == t.argmax()).sum():2d}/10", file=out)
r = np.diff(load(C + "one-offs/root.rgb"), axis=0); r = r * (np.abs(r).max(1, keepdims=True) < 25)
for j in range(16):
    p = f"{C}series/locus-{j}.rgb"
    if not os.path.exists(p): continue
    d = np.diff(load(p), axis=0); d = d * (np.abs(d).max(1, keepdims=True) < 25); b = []
    for a in (np.abs(r).sum(1), *r.T):
        for c in (np.abs(d).sum(1), *d.T):
            a0 = a - a.mean(); c0 = c - c.mean(); M = 1 << 21; cc = np.fft.irfft(np.fft.rfft(a0, M) * np.conj(np.fft.rfft(c0, M)), M) / np.sqrt((a0 @ a0) * (c0 @ c0)); cc = np.r_[cc[-300:], cc[:301]]; b.append((abs(cc[300]), np.abs(np.delete(cc, 300)).max()))
    z = max(b); print(f"ROOT against LOCUS {j}: in step {z[0]:.4f}, best of 600 shifts for that pair {z[1]:.4f}", file=out)
