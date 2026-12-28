"""python frames.py : checks A, B and C of CHECKS.txt. Run in the project folder. Reads the video as a stream, 3,000 frames at a time."""
import subprocess, glob, numpy as np
f = glob.glob("one-offs/second-channel/*HARVEST-*.webm")[0]; old = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(-1, 3).astype(int)
p = subprocess.Popen(["nice", "ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-map", "0:v:0", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
B = 7500; n = 0; last = None; M = []; share = [[] for _ in range(15)]; dots = []
while b := p.stdout.read(B * 3000):
    a = np.frombuffer(b, np.uint8).reshape(-1, 2500, 3).astype(np.int16); m = np.median(a, 1); M.append(m)
    d = np.abs(a - m[:, None]).max(2) > 60; dots.append(d.sum(1)); dd = d if last is None else np.concatenate([last, d]); k0 = n if last is None else n - 1
    c = (dd[1:] & dd[:-1]).sum(1); s = np.minimum(dd[1:].sum(1), dd[:-1].sum(1)); ok = np.flatnonzero(s >= 3)
    for r in range(15): u = ok[(k0 + ok) % 15 == r]; share[r].append(np.c_[c[u], s[u]])
    last = d[-1:]; n += len(a)
M = np.concatenate(M); dots = np.concatenate(dots); D = np.abs(M - old[:n]).max(1)
print("A frames", n, "| largest difference from the saved colours, levels: middle", np.median(D), "99.9%", np.percentile(D, 99.9), "highest", D.max())
print("  dots in a frame: middle", np.median(dots), "| frames with none", (dots == 0).sum())
for r in range(15): q = np.concatenate(share[r]); print("B k mod 15 = %2d: pairs %6d, dots shared %.3f" % (r, len(q), q[:, 0].sum() / q[:, 1].sum()))
P = old[:525000].reshape(700, 750, 3); eq = [c for c in range(1, 750) if np.abs(P[:, c] - P[:, c - 1]).max() < 30]; print("  columns within 30 levels of the one before:", len(eq), "first", eq[:4], "steps", sorted(set(np.diff(eq).tolist())))
Q = np.delete(P, eq, 1).max(2); a, z = Q[0] > 128, Q[699] > 40; print("C lit places of 700: row 0", a.sum(), "row 699", z.sum(), "| row 699 brightest", P[699].max(0))
for nm, y in (("as it is", z), ("backwards", z[::-1])): e = [(np.roll(y, k) == a).mean() for k in range(700)]; print("  same as row 0,", nm, "%.3f" % e[0], "| best of 699 shifts %.3f" % max(e[1:]))
