"""Checks for the page CRIMP.   python -B check.py CRIMP.webm Crimp_patterns.png crimp.n25.png    (numpy, Pillow, ffmpeg)"""
import sys, subprocess, numpy as np
from PIL import Image
run = lambda *a: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", sys.argv[1], *a, "-"], capture_output=True, check=True).stdout
v = np.frombuffer(run("-f", "rawvideo", "-pix_fmt", "gray"), "u1").reshape(-1, 50, 50).astype(float)
s = np.frombuffer(run("-ar", "44100", "-ac", "2", "-f", "f32le"), "<f4").reshape(-1, 2) * 128. + 128
S = [(.676, 14.188), (23.2214, 33.2213), (42.2547, 46.188), (49.988, 55.788), (59.3547, 66.7213), (75.488, 84.2546)]
print("frames", len(v), "| frames that differ from the one before", int((np.abs(np.diff(v, axis=0)).max((1, 2)) > 0).sum()), "| sound", round(len(s) / 44100, 3), "s")
print("LEFT, share of time near byte 0, near 255, elsewhere (within 12):")
al = []
for a, b in S:
    x = s[int(a * 44100):int(b * 44100), 0]; al.append(x); print(f"  {a:.1f} s: {(x < 12).mean():.3f} {(x > 243).mean():.3f} {((x >= 12) & (x <= 243)).mean():.3f}  largest {x.max():.1f} median {np.median(x):.1f}")
x = np.concatenate(al); print(f"  all sounding parts: {(x < 12).mean():.3f} {(x > 243).mean():.3f} {((x >= 12) & (x <= 243)).mean():.3f}")
# clicks a second, left: rises through the middle after 100 ms of low
def like(a, b): a = a - a.mean(); b = b - b.mean(); n = np.linalg.norm(a) * np.linalg.norm(b); return float((a * b).sum() / n) if n else float("nan")
F = [(21, 425), (697, 996), (1268, 1385), (1500, 1673), (1781, 2001), (2265, 2527)]
print("PICTURE, likeness of all pixels of a stretch with the same stretch L frames later: best L from 5 to 100, next best away from it, and each stretch's largest pixel")
for a, b in F:
    q = [like(v[a:b - L], v[a + L:b]) for L in range(5, min(100, b - a - 20))]; o = np.argsort(q)[::-1]; k = [i for i in o if (i + 5) % 42]
    print(f"  frames {a}-{b}: best {o[0] + 5} ({q[o[0]]:.3f}); at 42 {q[37]:.3f}; best not a multiple of 42: {k[0] + 5} ({q[k[0]]:.3f}); largest pixel {v[a:b].max():.0f}")
sp = v.sum((1, 2)); print("spot frames lit at start:", np.flatnonzero(sp[:60] > 300).tolist(), "| lit frames after 2527:", (np.flatnonzero(sp[2528:] > 300) + 2528).tolist(), "| brightest of the last 170 frames", v[2530:].max())
g = np.asarray(Image.open(sys.argv[2]).convert("RGBA")).astype(float); al_ = g[..., 3]; g = g[..., :3].mean(2); R, C = g.shape[0] // 50, g.shape[1] // 50; c = g.reshape(R, 50, C, 50).transpose(0, 2, 1, 3).reshape(-1, 50, 50)
print("COMMUNITY'S PICTURE", g.shape, "rows", R, "of", C, "| white cells at the end:", int((c.min((1, 2)) > 250).sum()))
cs = c.sum((1, 2)); n = min(len(v), len(c)); 
for name, a, b in [("spot", 0, 20)] + [(f"stretch {i+1}", *f) for i, f in enumerate(F)]:
    t = sorted(((like(v[a:b], c[a + d:b + d]), d) for d in range(-30, 140) if a + d >= 0 and b + d <= len(c)), reverse=True); print(f"  {name}: fits at {t[0][1]:+d} frames, likeness {t[0][0]:.3f}, next {t[1][1]:+d} {t[1][0]:.3f}")
lit = np.flatnonzero((cs > 300) & (c.min((1, 2)) < 250)); print("  lit cells after 2,528:", lit[lit > 2560].tolist())
e = np.asarray(Image.open(sys.argv[3]).convert("L")).astype(float); print("EMBLEM", e.shape); 
from PIL import Image as I
for n_, m in (("mean", v.mean(0)), ("max", v.max(0))): print("  likeness with our", n_, round(like(np.asarray(I.fromarray(e.astype("u1")).resize((50, 50), 4)).astype(float), m), 3))
# right channel: strength of pitches
x = np.concatenate([s[int((a + .05) * 44100):int((b - .05) * 44100), 1] for a, b in S]); W = np.hanning(4096); P = np.mean([np.abs(np.fft.rfft((x[i:i + 4096] - 40) * W)) ** 2 for i in range(0, len(x) - 4096, 4096)], 0); f = np.fft.rfftfreq(4096, 1 / 44100)
print("RIGHT, strength in dB by band:", [(a, b, round(float(10 * np.log10(P[(f >= a) & (f < b)].mean())), 1)) for a, b in ((3000, 4000), (4000, 4600), (4600, 4800), (4800, 5000), (5000, 5500), (5500, 8000), (8000, 12000))])
