"""The two drawings and two sounds of the page on RELOCK.  Run from the project folder: python -B analysis/relock-page/figures.py > analysis/relock-page/figures.txt"""
import sys, glob, subprocess, re, numpy as np
sys.path.insert(0, "analysis/shorter-pages"); from kit import *
O = "analysis/relock-page/"; A = glob.glob("one-offs/first-channel/*LOCK-P5*")[0]; B = glob.glob("one-offs/second-channel/RELOCK*.webm")[0]
def sound(t, d, sr=44100): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t), "-i", B, "-t", str(d), "-map", "0:a:0", "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, "<f4").reshape(-1, 2)
def frame(p, n): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", p, "-map", "0:v:0", "-vf", f"select=between(n\\,{n}\\,{n + 99})", "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, check=True).stdout, np.uint8).reshape(-1, 50, 50, 3)
N0 = 25001; a, b = frame(A, N0), frame(B, N0)
def drop(f): g = f.astype(float).mean(3).reshape(len(f), -1); m = np.median(g, 1); return (m - g.min(1)) / m, m
(ka, ma), (kb, mb) = drop(a), drop(b); good = np.flatnonzero((ka > .5) & (kb > .5) & (ma > 60)); print("of frames", N0, "to", N0 + len(a) - 1, "a clear dot in both:", (good + N0).tolist()); pick = good[[0, 1]]
im, d = sheet(1160)
for c, (nm, f) in enumerate((("LOCK", a), ("RELOCK", b))):
    x0 = 20 + c * 500; words(d, x0, 50, nm, n=42)
    for r in range(2):
        y0 = 80 + r * 540; put(im, f[pick[r]], x0, y0, 460, 460); y, x = np.unravel_index(f[pick[r]].astype(int).sum(2).argmin(), (50, 50)); ring(d, x0 + int((x + .5) * 9.2), y0 + int((y + .5) * 9.2), 34, ORANGE); words(d, x0, y0 + 508, f"frame {N0 + pick[r]}", DIM); print(nm, "frame", N0 + pick[r], "middle colour", np.median(f[pick[r]].reshape(-1, 3), 0), "darkest pixel: column", x, "row", y, "colour", f[pick[r]][y, x])
im.save(O + "dots.png", optimize=True)
# cuts and breaks
im, d = sheet(1380)
def wave(t, dur, y0, h, title):
    s = sound(t, dur)[:, 0]; W = 960; k = len(s) // W; s = s[:k * W].reshape(W, k); words(d, 20, y0 - 22, title); mid = y0 + h // 2
    d.line([20, mid, 980, mid], fill="#444444", width=2)
    for i in range(W): d.line([20 + i, mid - s[i].max() * h / 2 * 1.1, 20 + i, mid - s[i].min() * h / 2 * 1.1], fill=BLUE, width=2)
wave(1010.75, .2, 80, 260, "0.2 seconds from 16:50.75: cut 61 times a second"); wave(1010.6, 2, 450, 260, "2 seconds from 16:50.6: a break")
rows = re.findall(r"(\d+\.\d):(\d+)\+(\d+);", open(O + "gate.txt").read()); x0, y0, w, h = 90, 830, 880, 420; words(d, 20, y0 - 22, "Silent periods in each break")
for v in (0, 20, 40): yy = y0 + h - v / 55 * h; d.line([x0, yy, x0 + w, yy], fill="#444444", width=2); words(d, 20, yy + 12, str(v), DIM)
for m in (0, 5, 10, 15, 20, 25): xx = x0 + m * 60 / 1650 * w; words(d, xx, y0 + h + 48, f"{m}:00", DIM, 34, "ms")
n = 0
for t, p, q in rows:
    if float(t) < 1 or t == "864.6" or min(int(p), int(q)) < max(int(p), int(q)) / 2 - 1: continue          # the start of the video, a pair between two breaks, and two breaks read only in part
    xx, yy = x0 + float(t) / 1650 * w, y0 + h - (int(p) + int(q)) / 55 * h; d.ellipse([xx - 5, yy - 5, xx + 5, yy + 5], fill=ORANGE); n += 1
words(d, 500, y0 + h + 100, "Time in the video", DIM, 34, "ms"); im.save(O + "breaks.png", optimize=True); print("breaks drawn:", n, "of", len(rows), "pairs")
for nm, t, du in (("start", 0, 14), ("breaks", 1002, 20)):
    s = sound(t, du); s = s - s.mean(0); r, top = np.sqrt((s ** 2).mean()), abs(s).max(); k = min(.06 / r, .5 / top); print(nm, "from", t, "s,", du, "s, multiplied by", round(float(k), 3))
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", "2", "-i", "-", "-map_metadata", "-1", "-b:a", "96k", O + nm + ".mp3"], input=(s * k).astype("<f4").tobytes(), check=True)
# likeness of the sides at full rate
s = []; [s.append(np.corrcoef(sound(t, 30).T)[0, 1]) for t in range(0, 1620, 90)]; print("left with right in 18 stretches of 30 s:", np.round(s, 2).tolist())
