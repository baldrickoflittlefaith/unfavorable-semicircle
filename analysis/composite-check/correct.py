"""Correct pictures for the faulty ones, from the colours of the saved videos, every frame, enlarged by a whole number. Nothing is smoothed. Places without a frame are dark blue (16, 20, 60).
OMP_NUM_THREADS=1 nice PY -B analysis/composite-check/correct.py > analysis/composite-check/correct.txt"""
import sys, subprocess, glob as G; sys.path.insert(0, "analysis/composite-check")
from straight import *
from PIL import Image
H = "analysis/composite-check/"; E = np.array([16, 20, 60], np.float32); n = np.load
def lay(v, w, h=None):
    h = h or -(-len(v) // w); o = np.tile(E, (h * w, 1)); o[:len(v)] = v; return o.reshape(h, w, 3)
def save(name, a, z): i = Image.fromarray(a.round().clip(0, 255).astype(np.uint8)); i.resize((i.width * z, i.height * z), Image.NEAREST).save(H + name, optimize=True); print(name, "own size", i.size, "enlarged", z)
def six01(p):      # the stored numbers of the middle of every frame, read by BT.601, whatever the label says
    w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip().split(",")[:2]); W, Q = 16, 16
    c = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "2", "-i", p, "-an", "-fps_mode", "passthrough", "-vf", f"crop={W}:{Q}", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], stdout=subprocess.PIPE); o = []; s = W * Q * 3 // 2
    while True:
        b = c.stdout.read(s * 4096)
        if not b: break
        b = np.frombuffer(b, np.uint8).reshape(-1, s); o.append(np.stack([np.median(b[:, :W * Q], 1), np.median(b[:, W * Q:W * Q * 5 // 4], 1), np.median(b[:, W * Q * 5 // 4:], 1)], 1))
    y, u, v = np.concatenate(o).astype(np.float32).T; y = 1.16438 * (y - 16); u, v = u - 128, v - 128; return np.stack([y + 1.59603 * v, y - .39176 * u - .81297 * v, y + 2.01723 * u], 1).clip(0, 255)
save("JALVINSACH-correct-500x500.png", lay(rgb("one-offs/jalvinsach.rgb"), 500), 2)
save("574016-correct-26x30.png", lay(rgb("one-offs/574016.rgb"), 26), 20)
F = rgb("series/fend-*.rgb"); s = 198 * 297 + 4; save("FEND-chart-3-correct-297x99.png", F[s:s + 297 * 99].reshape(99, 297, 3), 4)
R = six01(next(iter(G.glob("archive-org/unfavorable-semicircle-archive/extracted/*/Third YouTube/*ROOT.webm")))); print("ROOT frames", len(R)); L = rgb("series/locus-12.rgb"); m = min(len(L), len(R)); print("   ROOT read by BT.601 against LOCUS 12, average difference", np.abs(R[:m] - L[:m]).mean().round(2), "; the viewer's ROOT", np.abs(rgb("one-offs/root.rgb")[:m] - L[:m]).mean().round(2))
save("ROOT-correct-887x887.png", lay(R, 887, 887), 1); P, ok = pic(D + "ROOT-alpha.full.png"); straight("ROOT-alpha.full.png, against ROOT read by BT.601", P, ok, R)
o = []
for k in "260265 673624 160096 629096 544105 537539 953125 254167 347862 113450".split():
    v = rgb(f"series/numbered-{k}.rgb"); o.append(v[np.minimum((np.arange(10000) * 30 / 55.5).astype(int), len(v) - 1)].reshape(10, 1000, 3))
save("NUMBERED-correct-1000x100.png", np.concatenate(o), 2)
x = rgb("one-offs/n-brill.rgb"); P, ok = pic(D + "BRILLN_composite.png")
for q in (0, 26, 52, 78): straight(f"BRILLN_composite.png, one pixel for 104 1/6 frames, from frame {q}", P, ok, x[np.minimum((np.arange(6002) * 625 / 6 + q).astype(int), len(x) - 1)])
P, ok = pic(D + "HARVEST_composite.png"); V = rgb("one-offs/harvest.rgb"); i = np.arange(P.shape[0] * P.shape[1])
for q in (0, 62, 124, 186, 217): straight(f"HARVEST_composite.png, two frames passed over in every 250, the first after {248 - q}", P, ok, V[np.clip(i + 2 * ((i + q) // 248), 0, len(V) - 1)])
