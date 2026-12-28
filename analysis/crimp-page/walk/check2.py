"""Second round of checks for the page CRIMP.   python -B check2.py CRIMP.webm Crimp_patterns.png crimp.n25.png    (numpy, Pillow, ffmpeg)
A. the last 11 frames of the community's sheet against CRIMP's first ones. B. the emblem against sums of the saved frames.
C. does the picture go on after each pause, by pixels: each stretch as 42 mean frames, laid on the next stretch at all 42 delays. D. pitches of both channels above and below 4,800 Hz."""
import sys, subprocess, numpy as np
from PIL import Image
run = lambda *a: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", sys.argv[1], *a, "-"], capture_output=True, check=True).stdout
v = np.frombuffer(run("-f", "rawvideo", "-pix_fmt", "gray"), "u1").reshape(-1, 50, 50).astype(float)
like = lambda a, b: float(np.corrcoef(a.ravel(), b.ravel())[0, 1])
g = np.asarray(Image.open(sys.argv[2]).convert("L")).astype(float); c = g.reshape(65, 50, 42, 50).transpose(0, 2, 1, 3).reshape(-1, 50, 50)
end = c[2700:2711]; print("A. sheet frames", int((c.min((1, 2)) < 250).sum()), "| the last 11 on the first frames, by start:", [(k, round(like(end, c[k:k + 11]), 3)) for k in range(0, 10)], "\n   light, last 11:", (end.sum((1, 2)) / 1000).round(1).tolist(), "first 19:", (c[:19].sum((1, 2)) / 1000).round(1).tolist())
e = np.asarray(Image.open(sys.argv[3]).convert("L").resize((50, 50), 4)).astype(float); s = v.sum(0)
print("B. emblem against min(255, k x sum):", [(k, round(like(e, np.minimum(255, k * s)), 3)) for k in (.005, .01, .02, .05, .1, .2, .5, 1)])
F = [(21, 425), (697, 996), (1268, 1385), (1500, 1673), (1781, 2001), (2265, 2527)]; cut = [0, 271, 542, 656, 763, 1026]
def turn(a, b, off): k = (np.arange(a, b) - off) % 42; return np.array([np.log1p(v[a:b][k == i].mean(0)) for i in range(42)])
for name, off in (("pauses taken out", cut), ("pauses counted", [0] * 6)):
    T = [turn(a, b, o) for (a, b), o in zip(F, off)]
    for i in range(5):
        q = [like(T[i], np.roll(T[i + 1], h, 0)) for h in range(42)]; o = np.argsort(q)[::-1]; print(f"C. {name}: {i+1} and {i+2}: at 0 {q[0]:.3f}; best {q[o[0]]:.3f} at {o[0]}, next {q[o[1]]:.3f} at {o[1]}")
w = np.frombuffer(run("-ar", "44100", "-ac", "2", "-f", "f32le"), "<f4").reshape(-1, 2) * 128.; f = np.fft.rfftfreq(4096, 1 / 44100); H = np.hanning(4096)
for ch in (0, 1): x = np.concatenate([w[int(a / 30 * 44100) + 4000:int(b / 30 * 44100) - 4000, ch] for a, b in F]); P = np.mean([np.abs(np.fft.rfft((x[i:i + 4096] - x[i:i + 4096].mean()) * H)) ** 2 for i in range(0, len(x) - 4096, 4096)], 0); print("D.", ("left", "right")[ch], [(a, round(float(10 * np.log10(P[(f >= a) & (f < a + 200)].mean())), 1)) for a in range(4000, 6000, 200)])
