"""control.py TMPDIR: small videos made by this project (OURS, not from any channel), put through the rules of CHECKS.txt -> results/control.txt
Each is 50 x 50, one colour a frame, 0 to 14 new one-pixel dots of any shade a frame; saved first as H.264 (as an upload), then as VP8 or H.264 at about the size a frame the real files have.
  dots, then rate      a picture drawn with dots at F, turned into f by ffmpeg
  rate, then dots      the list of colours turned by the same rule (ffmpeg's own output on plain frames), dots drawn afterwards
  triangles            corners 1 2 3 3 4 1 of squares, new dots on every frame, no change of rate
Run: nice python -B analysis/frame-rate/control.py TMPDIR"""
import os, subprocess, sys
import numpy as np
sys.path.insert(0, "analysis/frame-rate")
from frames import measure
from rules import *
T = sys.argv[1] + "/"; N = 36000; r = np.random.default_rng(24); out = open("analysis/frame-rate/results/control.txt", "w")
def say(s): print(s, flush=True); print(s, file=out, flush=True)
say(__doc__.split("\n")[0])

def picture(n, w=300):
    a = r.normal(0, 1, (n // w + 1, w, 3)); k = np.exp(-np.arange(-12, 13) ** 2 / 18.)
    for ax in (0, 1): a = np.apply_along_axis(np.convolve, ax, a, k, "same")
    a = a / a.std() * 45 + 125 + r.normal(0, 5, a.shape); return np.clip(a, 20, 235).reshape(-1, 3)[:n]

def squares(n, side=8):
    c = np.cumsum(r.normal(0, 6, (n // 6 + 1, 3)), 0) % 340; c = np.abs(c - 170) + 35; u = r.normal(size=(len(c), 3)); u /= np.linalg.norm(u, axis=1)[:, None]
    v = np.cross(u, r.normal(size=(len(c), 3))); v /= np.linalg.norm(v, axis=1)[:, None]; u *= side; v *= side
    return np.stack([c, c + u, c + u + v, c + u + v, c + v, c], 1).reshape(-1, 3)[:n]

def draw(rgb, dots=True):
    f = np.repeat(np.rint(rgb).astype(np.uint8)[:, None], 2500, 1)
    if dots:
        for i, c in enumerate(r.integers(0, 15, len(f))): f[i, r.integers(0, 2500, c)] = r.integers(0, 256, (c, 1))
    return f

def ff(raw, *a): return subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "50x50", *a], input=raw, capture_output=True, check=True).stdout

def save(raw_rate, frames, rate, name, codec, bits):
    ff(frames.tobytes(), "-r", raw_rate, "-i", "-", "-r", rate, "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", "-y", T + "up.mp4")
    enc = ["-c:v", "libvpx", "-deadline", "good", "-cpu-used", "4"] if codec == "vp8" else ["-c:v", "libx264"]
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", T + "up.mp4", *enc, "-b:v", bits, "-pix_fmt", "yuv420p", "-y", T + name], check=True)
    m = measure(T + name, 50, 50); size = os.path.getsize(T + name) / len(m); os.remove(T + name); return m, size

def judge(label, m, size, F, f):
    fr, pw, held = rhythm(m); s = f"{label:44s} {len(m)} frames, {size:4.0f} bytes a frame | rhythm {fr:.4f} (power {pw:.0f}; {1 - F / f:.4f} expected), held {held:.2f}"
    if f == 30 and F in (25, 30):
        win, how = phase(m); p = int(np.bincount(win).argmax()); k = np.arange(1, len(m)) % 6; a, b = dots(m, k == p), dots(m, k != p)
        s += f" | place {p}, {np.mean(win == p):.0%} of {len(win)} blocks ({how}) | Q {back_to_first(m, p):.2f} | equal frames {a[2]:.3f} at the repeat, {b[2]:.3f} elsewhere | dots: overlap {a[1]:.2f} ({a[0]} pairs), {b[1]:.2f} elsewhere"
        mix = np.concatenate([np.roll(g, i, 0) for g, i in zip(m[:len(m) // 6 * 6].reshape(-1, 6, m.shape[1]), r.integers(0, 6, len(m) // 6))]); w2, _ = phase(mix); s += f" | groups turned at random: best place wins {np.bincount(w2, minlength=6).max() / len(w2):.0%}"
    else:
        h = steps(m) < .25; j = dots(m, m[1:, 3] > 0); n = dots(m, m[1:, 3] == 0); s += f" | equal frames {m[1:, 3].mean():.3f} | dots on equal frames {j[1]:.2f} ({j[0]} pairs), on others {n[1]:.2f}"
    say(s)

for codec, bits in (("vp8", "20k"), ("vp8", "40k"), ("h264", "110k")):
    tag = f"{codec} {bits}"
    judge(f"OURS {tag}: dots, then 25 to 30", *save("25", draw(picture(N)), "30", "a.webm" if codec == "vp8" else "a.mp4", codec, bits), 25, 30)
    c = picture(N); plain = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "2x2", "-r", "25", "-i", "-", "-r", "30", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], input=np.repeat(np.rint(c).astype(np.uint8)[:, None], 4, 1).tobytes(), capture_output=True).stdout, np.uint8).reshape(-1, 4, 3)[:, 0]
    judge(f"OURS {tag}: 25 to 30, then dots", *save("30", draw(plain), "30", "a.webm" if codec == "vp8" else "a.mp4", codec, bits), 25, 30)
    judge(f"OURS {tag}: two triangles, dots", *save("30", draw(squares(N)), "30", "a.webm" if codec == "vp8" else "a.mp4", codec, bits), 25, 30)
    judge(f"OURS {tag}: two triangles 1 level wide, dots", *save("30", draw(squares(N, 1)), "30", "a.webm" if codec == "vp8" else "a.mp4", codec, bits), 25, 30)
    judge(f"OURS {tag}: no repeats, dots", *save("30", draw(picture(N)), "30", "a.webm" if codec == "vp8" else "a.mp4", codec, bits), 30, 30)
    judge(f"OURS {tag}: 25 to 30, no dots", *save("25", draw(picture(N), False), "30", "a.webm" if codec == "vp8" else "a.mp4", codec, bits), 25, 30)
for F, f in (("24", "30"), ("24000/1001", "30"), ("23", "30"), ("14", "15"), ("15", "30"), ("25", "30000/1001")): judge(f"OURS h264 110k: dots, then {F} to {f}", *save(F, draw(picture(N // 2)), f, "a.mp4", "h264", "110k"), eval(F), eval(f))
