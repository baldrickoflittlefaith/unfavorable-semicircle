"""The main figures of the page on LOCK that need no program file, measured again with code of its own. Run from the project's top folder:
  nice python3 -B analysis/lock-page/recheck.py > analysis/lock-page/recheck.txt"""
import glob, subprocess, numpy as np
R = 48000; video = glob.glob("one-offs/first-channel/*LOCK-P5*")[0]
cor = lambda a, b: float(np.corrcoef(a, b)[0, 1])
g = np.fromfile("viewer/composites/one-offs/lock.rgb", np.uint8).reshape(-1, 3).astype(float).mean(1)
def table(g): return {d: cor(g[:-d], g[d:]) for d in range(60, 400)}
t = table(g); best = max(t, key=t.get); print("frames", len(g), "| likeness to the frame N earlier, N 60 to 399: best", best, round(t[best], 3), "| median", round(float(np.median(list(t.values()))), 3), "| at 190 and 250", round(t[190], 2), round(t[250], 2))
q = [max(table(np.random.default_rng(s).permutation(g)).values()) for s in range(20)]; print("control: the same frames in 20 random orders, best likeness at any N:", round(max(q), 3))
def sound(a, s): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-i", video, "-t", str(s), "-map", "0:a", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2).astype(float)
x = sound(35, 60)[:, 0]; w = x[:len(x) // 128 * 128].reshape(-1, 128); p = w.max(1); u = {d: cor(p[:-d], p[d:]) for d in range(60, 400)}; b = max(u, key=u.get)
print("left channel 0:35 to 1:35, highest of every 128 samples: best row", b, round(u[b], 2), "| best more than 10 away", round(max(v for d, v in u.items() if abs(d - 256) > 10), 2))
for a in (20, 312, 1200, 1530):
    y = sound(a, 4)[:, 1]; n = 48000; c = {d: cor(y[:n], y[d:d + n]) for d in range(11000, 12600)}; m = max(c, key=c.get); print(f"right channel at {a} s: strongest repeat {m} samples, likeness {c[m]:.3f}")
