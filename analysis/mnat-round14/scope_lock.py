"""Test 1c: LOCK at 1543 s, left against right. Run: python3 -B scope_lock.py"""
import subprocess, glob, numpy as np
from PIL import Image, ImageDraw
SR = 44100; f = [l.rstrip("\n").split("\t")[3] for l in open("analysis/mnat-round14/scope_list.tsv") if l.startswith("LOCK\t")][0]
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", "1541", "-t", "6", "-i", f, "-vn", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2); a = x[2 * SR:3 * SR]; q = np.quantile(np.abs(a - a.mean(0)), .998, axis=0); m = a.mean(0); S = 380
P = [("whole second", a)] + [(f"quarter {k+1}", a[k * SR // 4:(k + 1) * SR // 4]) for k in range(4)] + [("right one second later", np.stack([a[:, 0], x[3 * SR:4 * SR, 1]], 1)), ("right 0.31 s later", np.stack([a[:, 0], x[2 * SR + 13671:3 * SR + 13671, 1]], 1)), ("next second", x[3 * SR:4 * SR])]
im = Image.new("L", (4 * S, 2 * (S + 14)), 40); d = ImageDraw.Draw(im)
for n, (t, y) in enumerate(P):
    y = (y - m) / q; u = np.clip((y[:, 0] + 1.1) / 2.2 * S, 0, S - 1).astype(int); w = np.clip((1.1 - y[:, 1]) / 2.2 * S, 0, S - 1).astype(int); h = np.bincount(w * S + u, minlength=S * S).reshape(S, S); X, Y = n % 4 * S, n // 4 * (S + 14); im.paste(Image.fromarray((np.minimum(h / 3, 1) ** .5 * 255).astype(np.uint8)[:S - 2, :S - 2]), (X, Y + 14)); d.text((X + 3, Y + 1), t, fill=255)
im.save("analysis/mnat-round14/scope_lock.png")
