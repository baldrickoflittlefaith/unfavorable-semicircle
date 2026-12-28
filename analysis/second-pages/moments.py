"""When pictures and sounds change. Run from the project folder: nice python3 -I analysis/second-pages/moments.py > analysis/second-pages/moments.txt"""
import subprocess
import numpy as np
exec(open("analysis/second-pages/sounds.py").read().split('print("1.')[0])
def frames(f, s): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout, np.uint8).reshape(-1, s, s, 3).astype(int)
print("1. HOLDOUT: place in the second where the average spectrum changes most (0.4 s before against 0.4 s after, steps of 0.02 s), 300 s from each start")
for t0 in (0, 900, 1500, 2100, 3000, 3900, 4500, 5100):
    y = snd(one("HOLDOUT"), 16000, t0, 300)[:, 0]; n = len(y) // 160 - 2
    F = np.stack([np.log(np.abs(np.fft.rfft(y[i * 160:i * 160 + 320] * np.hanning(320)))[2:140] + .01) for i in range(n)]); C = np.cumsum(np.r_[np.zeros((1, 138)), F], 0)
    ch = lambda t: np.abs((C[t] - C[t - 40]) / 40 - (C[t + 40] - C[t]) / 40).mean(1)
    G = np.array([ch(np.arange(100 + p, n - 141, 100)).mean() for p in range(0, 100, 2)]); print(f"   from {t0:4d} s: largest {G.max():.3f} at {G.argmax() * .02:.2f} s past the second, smallest {G.min():.3f}")
for v, s in (("RECOVER", 52), ("UPRIGHT", 50), ("LANYARD", 50), ("HULL", 50)):
    x = frames(one(v), s); d = np.abs(np.diff(x, axis=0)).mean((1, 2, 3)); fps = {"LANYARD": 15}.get(v, 30); big = np.flatnonzero(d > 4) + 1
    sp = np.ptp(x.reshape(len(x), -1), axis=1)
    print(f"2. {v}: {len(x)} frames of {s} x {s}; mean change over 4 of 255 at {len(big)} frames; exactly the same as the one before: {(d == 0).sum()}")
    print("   seconds:", (big[:70] / fps).round(2).tolist()); print("   all black frames:", int((x.reshape(len(x), -1).max(1) < 12).sum()), "first", np.flatnonzero(x.reshape(len(x), -1).max(1) < 12)[:1], " grey, spread under 40:", int((x.reshape(len(x), -1).std(1) < 15).sum()))
x = frames(one("LONE"), 16); m = x.max(3); lit = m.max(0); print("3. LONE:", len(x), "frames; places ever brighter than 20:", int((lit > 20).sum()), "than 40:", int((lit > 40).sum()), "; brightest", lit.max())
for y0, x0 in np.argwhere(lit > 40): print(f"   row {y0} column {x0}: {x[:, y0, x0].min(0)} to {x[:, y0, x0].max(0)}")
b = m.reshape(len(x), -1).max(1).astype(float); s = [np.corrcoef(b[:-l], b[l:])[0, 1] for l in range(10, 600)]; o = np.argsort(s)[::-1][:5]; print("   brightest place, like itself after:", [(int(i + 10), round(s[i], 2)) for i in o], "frames")
