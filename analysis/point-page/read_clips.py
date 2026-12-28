"""The 44 colours of every saved clip of POINT, against the community's picture.   nice PYTHON -B analysis/point-page/read_clips.py WORK      (about 10 minutes; writes WORK/clips.npz, prints the comparison)
A clip has 132 frames. The middle half of each frame is averaged to one colour; the colour of step k is taken from frame 3k + 1, the middle one of its three frames. Which number a clip has: transcripts/twitter/point-positions.csv."""
import csv, subprocess, sys, numpy as np
from PIL import Image
D = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/POINT series/"; W = sys.argv[1]
T = np.asarray(Image.open("sources/community-wiki/docs/POINT_composite.full.png").convert("RGBA")).reshape(-1, 4)[:5819 * 44].reshape(5819, 44, 4).astype(float)
N, C, S, bad = [], [], [], []
for r in csv.DictReader(open("transcripts/twitter/point-positions.csv", encoding="utf-8")):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-threads", "1", "-i", D + r["file"], "-vf", "crop=iw/2:ih/2,scale=1:1:flags=area,format=rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout
    V = np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(float)
    if len(V) != 132: bad.append((r["position"], len(V))); continue
    st = np.abs(np.diff(V, axis=0)).max(1); N.append(int(r["position"])); C.append(V[1::3]); S.append([st[i::3].mean() for i in range(3)])
N, C, S = np.array(N), np.array(C), np.array(S); np.savez(W + "/clips.npz", N=N, C=C)
d = np.abs(C - T[N, :, :3]).max(2); k = (T[N, :, 3] > 0).all(1); o = np.abs(C[:-1] - T[N[1:], :, :3]).max(2)
print("clips read", len(N), "; other than 132 frames", bad, "; numbers", N.min(), "to", N.max(), "; numbers twice", len(N) - len(set(N.tolist())), "; without a colour in the picture", int((~k).sum()))
print("mean change from one frame to the next, by the frame's place in three:", S.mean(0).round(2).tolist(), "; clips in which the third is the largest", int((S.argmax(1) == 2).sum()))
print("largest difference of the three colours, clip against picture, %d places: median %.1f, 95%% %.1f, 99%% %.1f, most %.1f ; against the next number: median %.1f" % (d[k].size, np.median(d[k]), *np.percentile(d[k], [95, 99]), d[k].max(), np.median(o)))
g = lambda X: (np.abs(X[:, 2] - X[:, 3]).max(1) <= 1) & (np.abs(X[:, 0] - X[:, 5]).max(1) <= 1)
for s in range(6):
    X = [c[(s - 44 * n) % 6:][:(44 - (s - 44 * n) % 6) // 6 * 6].reshape(-1, 6, 3) for n, c in zip(N, C)]; X = np.concatenate(X); print(f"   saved clips alone, groups of six from place {s}: 3rd = 4th and 1st = 6th, within 1 level, in {100 * g(X).mean():.1f}% of {len(X)}")
