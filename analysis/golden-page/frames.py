"""From the video to the picture: one colour per frame, 769 to a row. From the project folder (numpy, Pillow, ffmpeg; the time is printed):
   nice python3 -B analysis/golden-page/frames.py OUT.png > analysis/golden-page/frames.txt
Writes the picture to OUT.png and compares it with the saved colours (viewer/composites/one-offs/golden.rgb)."""
import subprocess, sys, time, numpy as np
from PIL import Image
t = time.time(); N = 50 * 50 * 3; v = "one-offs/second-channel/♐GOLDEN-c2kTtzjAtf8.webm"
p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", v, "-map", "0:v:0", "-fps_mode", "passthrough", "-sws_flags", "accurate_rnd+full_chroma_int+full_chroma_inp", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
means, med, at, rep, last = [], [], 0, [], None
while buf := p.stdout.read(N * 1024):
    a = np.frombuffer(buf, np.uint8).reshape(-1, 2500, 3); means.append(((a.sum(1, dtype=np.uint32) * 2 + 2500) // 5000).astype(np.uint8))
    if last is not None and (a[0] == last).all(): rep.append(at)
    rep += (at + 1 + np.flatnonzero((a[1:] == a[:-1]).all((1, 2)))).tolist(); last = a[-1].copy()
    k = np.arange((-at) % 50, len(a), 50); med.append(np.median(a[k], 1)); at += len(a)
assert p.wait() == 0
m = np.concatenate(means); w = round(len(m) ** .5); print("frames", len(m), "| side of the square", w, w * w == len(m), "| frames identical to the one before", len(rep)); q = np.diff(rep); print("frames between two repeats: middle", np.median(q), "| commonest", np.unique(q, return_counts=True)[0][np.argsort(-np.unique(q, return_counts=True)[1])][:5].tolist(), sorted(np.unique(q, return_counts=True)[1].tolist())[::-1][:5], "| in ten equal parts of the video", np.histogram(rep, 10, (0, len(m)))[0].tolist())
s = np.fromfile("viewer/composites/one-offs/golden.rgb", np.uint8).reshape(-1, 3); print("equal to the saved colours:", bool((s == m).all()))
d = abs(np.concatenate(med) - m[::50].astype(float)).max(1); print("average against middle value of the frame, every 50th frame: middle difference %.1f, 99%% under %.1f, largest %.1f" % (np.median(d), np.quantile(d, .99), d.max()))
Image.fromarray(m.reshape(w, w, 3)).save(sys.argv[1]); print("seconds", round(time.time() - t))
