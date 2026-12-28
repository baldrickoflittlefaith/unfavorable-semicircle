"""Split a joined DEPTH file into its pictures. python3 -I read_pictures.py VIDEO OUT.npz"""
import subprocess, sys
import numpy as np
W = 56; P = 36; E = 2   # 56 x 56 cut around the clip, which sits at 38 to 87 both ways
p = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "2", "-i", sys.argv[1], "-an", "-vf", f"crop={W}:{W}:{P}:{P}",
                      "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
# a change = at least 4 single pixels move by > 40 in brightness at once
starts, meds, dots = [], [], []
prev = None; run = []; n = 0
def close(run, start):
    # use the middle of the run, the coder settles there
    f = run[len(run) // 2].astype(int)
    c = f[5:-5, 5:-5].reshape(-1, 3); med = np.median(c, 0).astype(int)
    d = np.abs(f - med).max(2); d[:E] = d[E+50:] = 0; d[:, :E] = d[:, E+50:] = 0
    y, x = np.nonzero(d > 25)
    starts.append(start); meds.append(med)
    dots.append([(int(a) - E, int(b) - E, *map(int, f[b, a])) for a, b in zip(x, y)])
start = 0
while True:
    b = p.stdout.read(W * W * 3)
    if len(b) < W * W * 3: break
    f = np.frombuffer(b, np.uint8).reshape(W, W, 3)
    if prev is not None:
        d = np.abs(f.astype(int) - prev.astype(int)).max(2)
        if (d > 40).sum() >= 4:
            close(run, start); run = []; start = n
    run.append(f); prev = f; n += 1
close(run, start)
rows = [(i, *t) for i, ds in enumerate(dots) for t in ds]
np.savez_compressed(sys.argv[2], start=np.array(starts), colour=np.array(meds), dots=np.array(rows, np.int32), frames=n)
g = np.diff(starts + [n]); print(sys.argv[1], "frames", n, "pictures", len(starts))
print("held:", {int(k): int(v) for k, v in zip(*np.unique(g, return_counts=True))})
print("dots a picture:", np.bincount(np.bincount([r[0] for r in rows], minlength=len(starts)))[:40].tolist())
