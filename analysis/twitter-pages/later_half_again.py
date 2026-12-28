"""later_half_again.py WORK: analysis/reuse-source/later_half.py with the border at DEPTH 28512, the last number of July 2016. (The first version used 13976, where the saved tweets stop.) was DEPTH's November part made from HARVEST's YouTube video? Run from the project folder. See CHECKS.txt, test D."""
import sys, subprocess, numpy as np
from PIL import Image
W = sys.argv[1]; t = np.asarray(Image.open("sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png").convert("RGBA")).astype(int)
h = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8)[:750*700*3].reshape(700, 750, 3).astype(int)[:172][:, ((np.arange(700)+.5)*750/700).astype(int)]
ok = (t[..., 3] > 0).ravel(); D = t[..., :3].reshape(-1, 3); H = h.reshape(-1, 3); num = np.arange(172*700)//4; lit = ok & (H.max(1) > 40)
A = lit & (num <= 28512); B = lit & (num > 28512) & (num <= 30000); cell = (H//64)@[16, 4, 1]
# control: HARVEST's colours as one flat 50 x 50 frame each, H.264, read back from the middle of the frame
rng = np.random.default_rng(0); pick = np.sort(rng.choice(np.flatnonzero(B), min(4000, int(B.sum())), replace=False)); fr = np.repeat(np.repeat(H[pick].astype(np.uint8)[:, None, None], 50, 1), 50, 2)
def enc(fr, q): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "50x50", "-r", "15", "-i", "-", "-c:v", "libx264", "-crf", q, "-threads", "1", "-pix_fmt", "yuv420p", W+"/c.mp4"], input=fr.tobytes(), check=True); return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", W+"/c.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 50, 50, 3)[:, 20:30, 20:30].reshape(len(fr), -1, 3)
def med(x): return np.median(x, 1).astype(int)
once = med(enc(fr, "18")); C = {"copy of HARVEST, saved twice (maker, then Twitter)": med(enc(np.repeat(np.repeat(once.astype(np.uint8)[:, None, None], 50, 1), 50, 2), "26")), "copy of HARVEST, saved once": med(enc(fr, "26"))}
def share(d, c, cells, w): return sum(w[k]*d[c == k].mean() for k in cells)
for lim in (1, 3):
    dA, dB = ((abs(D-H).max(1) <= lim)[m] for m in (A, B)); cA, cB, cc = cell[A], cell[B], cell[pick]; cells = [k for k in range(64) if (cA == k).sum() > 50 and (cB == k).sum() > 50 and (cc == k).sum() > 10]; w = {k: (cB == k).sum() for k in cells}; s = sum(w.values()); w = {k: v/s for k, v in w.items()}
    a, b = share(dA, cA, cells, w), share(dB, cB, cells, w); print("within %d level(s), same kinds of colour (%d kinds, %d and %d lit pixels): June-July part %.3f, November part %.3f" % (lim, len(cells), A.sum(), B.sum(), a, b))
    for n, x in C.items(): v = share(abs(x-H[pick]).max(1) <= lim, cc, cells, w); print("     control, %s: %.3f ; the November part is %.0f%% of the way" % (n, v, 100*(b-a)/(v-a)))
