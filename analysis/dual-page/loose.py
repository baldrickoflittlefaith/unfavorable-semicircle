"""Control for joins.py: does an H.264 video make neighbouring triangles meet by itself?  Written before its result was known, 25 December 2026.
Every triangle of DUAL 4 (MP4 copy) is replaced by three random points round its middle, spread like the corners. Two frames a point, 50 x 50 pixels, 30 a second, sent through x264 at the bit rate of the real file's picture, decoded in the same way.
A second video has the same middles, but every two neighbours made into one face with four corners, 1 2 3 and 3 4 1, so that the count that a true list would give is known.
From the project folder: nice PYTHON -B analysis/dual-page/loose.py MP4COLOURS RATE > analysis/dual-page/loose.txt     (RATE in kbit/s)
Reading, fixed now: way 1 (sides 31-13, the opposite way) must not lead the other 17 ways by more than 2 to 1 in the loose points. DUAL leads by 17 to 1."""
import sys, os, io, contextlib, subprocess, numpy as np
M, RATE = sys.argv[1:3]
with contextlib.redirect_stdout(io.StringIO()): sys.argv = ["joins.py", M]; exec(open("analysis/dual-page/joins.py").read())
def send(P, name):
    f = np.repeat(P.round().clip(0, 255).astype(np.uint8), 2, axis=0); o = f"{M}/{name}.mp4"
    e = subprocess.Popen(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "50x50", "-r", "30", "-i", "pipe:0", "-threads", "1", "-c:v", "libx264", "-profile:v", "baseline", "-b:v", RATE + "k", "-pix_fmt", "yuv420p", o], stdin=subprocess.PIPE)
    for i in range(0, len(f), 4000): e.stdin.write(np.repeat(f[i:i + 4000], 2500, axis=0).tobytes())
    e.stdin.close(); e.wait(); r = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", o, "-vf", "scale=in_color_matrix=bt601", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE).stdout, np.uint8).reshape(-1, 2500, 3); out = np.concatenate([r[i:i + 4000].astype(np.uint32).mean(1).round().astype(int) for i in range(0, len(r), 4000)]); print(name, "file %.0f kbit/s" % (os.path.getsize(o) * 8 / len(f) * 30 / 1000), "frames", len(out)); return out
T = mp4[480000:600000:2].reshape(-1, 3, 3).astype(float); c = T.mean(1); rng = np.random.default_rng(5); s = np.sqrt(((T - c[:, None]) ** 2).mean() * 1.5)
move = lambda a: (np.diff(a[::2], axis=0) ** 2).sum(1)[: len(a) // 6 * 3 - 3].reshape(-1, 3).mean(0).round(2)
print("DUAL 4 as decoded: squared move within and between groups", move(mp4[480000:600000]), "|", strict(mp4[480000:600000:2]))
L = (c[:, None] + rng.normal(0, s, T.shape)).reshape(-1, 3); a = send(L, "loose"); print("squared move", move(a), "|", strict(a[::2])); print("   plain count:", count(a[::2]))
q = c[::2]; u, v = rng.normal(0, 1, (2, len(q), 3)); u /= np.linalg.norm(u, axis=1)[:, None]; v -= (v * u).sum(1)[:, None] * u; v /= np.linalg.norm(v, axis=1)[:, None]; r = s * 1.4
F = np.stack([q + r * u, q + r * v, q - r * u, q - r * v], 1); a = send(F[:, [0, 1, 2, 2, 3, 0]].reshape(-1, 3), "faces"); print("squared move", move(a), "|", strict(a[::2])); print("   plain count:", count(a[::2]))
