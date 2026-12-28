"""RELOCK's picture measured from the saved video.  Run from the project folder: python -B analysis/relock-page/video.py"""
import subprocess, glob, numpy as np
from PIL import Image
f = glob.glob("one-offs/second-channel/RELOCK*.webm")[0]; g = glob.glob("one-offs/first-channel/*LOCK-P5*")[0]
for p in (g, f):
    print(p.split("/")[-1][-24:], subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,r_frame_rate,sample_rate,channels,start_time:stream_tags=DURATION:format=duration", "-of", "compact=p=0:nk=1", p], capture_output=True, text=True).stdout.split())
def frames(p):
    """each frame as RGB: middle value of its 2,500 pixels, and mean brightness"""
    q = subprocess.Popen(["ffmpeg", "-v", "error", "-nostdin", "-threads", "1", "-i", p, "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE); out = []; flat = []
    while b := q.stdout.read(7500):
        a = np.frombuffer(b, np.uint8).reshape(-1, 3); m = np.median(a, 0); out.append(m); flat.append((abs(a.astype(int) - m).max(1) > 12).sum())
    return np.array(out), np.array(flat)
cor = lambda a, b: np.corrcoef(a.ravel(), b.ravel())[0, 1]
R, fr = frames(f); L, fl = frames(g); n = len(R)
print("frames RELOCK", n, "LOCK", len(L), " at 30 a second", round(n / 30, 2), "s")
s = np.fromfile("viewer/composites/one-offs/relock.rgb", np.uint8).reshape(-1, 3); print("largest difference from the saved composite", abs(s - R).max())
print("different colours RELOCK", len(np.unique(R, axis=0)), "LOCK", len(np.unique(L, axis=0)))
print("frames with the same colour as the frame before: RELOCK", (abs(np.diff(R, axis=0)).max(1) == 0).sum(), "LOCK", (abs(np.diff(L, axis=0)).max(1) == 0).sum())
r, l = R.mean(1), L.mean(1); d = abs(r - l)
print("frame by frame, colours", round(cor(R, L), 5), "brightness", round(cor(r, l), 5), "; over 3 levels apart", (d > 3).sum(), "most", round(d.max(), 1), "; mean difference", round((r - l).mean(), 3))
print("moved by -3..3 frames", [round(cor(r[3:-3], np.roll(l, k)[3:-3]), 3) for k in range(-3, 4)])
# does any single stretch sit one frame off?  100 frames at a time, shifts of up to 3 frames
bad = low = 0
for i in range(100, n - 200, 100):
    c = [cor(R[i:i + 100], L[i + k:i + k + 100]) if L[i:i + 100].std() > 3 else 0 for k in range(-3, 4)]
    if max(c) == 0: low += 1
    elif int(np.argmax(c)) != 3: bad += 1; print("  stretch", i, np.round(c, 2))
print("stretches of 100 frames that fit better at another place:", bad, " too dark to tell:", low)
# frames where LOCK differs clearly from both neighbours: RELOCK must follow the frame of the same number
j = np.arange(1, n - 1); e = lambda k: abs(R[j] - L[j + k]).max(1); o = np.minimum(abs(L[j] - L[j - 1]).max(1), abs(L[j] - L[j + 1]).max(1)) > 25
print("frames where LOCK is over 25 levels from both neighbours:", o.sum(), "; RELOCK nearest to the same number:", ((e(0) < e(1)) & (e(0) < e(-1)))[o].sum(), "; largest difference there", e(0)[o].max())
P = np.asarray(Image.open("sources/community-wiki/docs/june_22_LOCK_version.png").convert("RGB")).reshape(-1, 3).astype(float)
i = np.floor(np.arange(n) * 38 / 30 + .35).astype(int); print("against the picture of 2022, rule 19/15 n + 0.35:", round(cor(R, P[i]), 4), "; pixels no frame shows", 62500 - len(set(i)))
k = np.arange(60, 400); q = np.array([cor(r[x:], r[:-x]) for x in k]); print("row length: best", k[q.argmax()], round(q.max(), 3), {x: round(q[x - 60], 2) for x in (150, 190, 196, 197, 198, 205, 250)}, "middle of all", round(np.median(q), 3))
for m in (5, 10, 20, 30):
    z = np.arange(196 * m, 199 * m); w = [cor(r[x:], r[:-x]) for x in z]; print("  rows apart", m, "best", z[np.argmax(w)], "=", round(z[np.argmax(w)] / m, 2), "a row")
print("rows", round(n / 197.4, 2), "; pixels a second for 250 x 250:", round(62500 / (n / 30), 3))
print("dark frames (brightness under 40):", (r < 40).sum(), "of", n)
