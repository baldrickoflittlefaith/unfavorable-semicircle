"""pictures.py WEBM MP4 PICTURE2022 : part 3 of CHECKS.txt. The long BRILL 49999: frames of the MP4 against those of the WebM."""
import subprocess, sys, numpy as np
from PIL import Image
def dec(f):
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:v:0", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE); return np.frombuffer(p.stdout.read(), "u1").reshape(-1, 50, 50, 3)
w, m = dec(sys.argv[1]), dec(sys.argv[2]); print("frames: WebM", len(w), "MP4", len(m)); n = min(len(w), len(m))
mw, mm = w.reshape(len(w), -1, 3).mean(1), m.reshape(len(m), -1, 3).mean(1); a, b = mw.mean(1), mm.mean(1)
print("3a. likeness of brightness, MP4 frame t+k against WebM frame t:", " ".join("%+d %.4f" % (k, np.corrcoef(a[5:n - 5], b[5 + k:n - 5 + k])[0, 1]) for k in range(-3, 4)))
d = np.abs(mw[:n] - mm[:n]).max(1); print("   largest difference of a colour, middle %.2f, 99 %% %.2f, highest %.2f; frames over 10 levels: %d" % (np.median(d), np.percentile(d, 99), d.max(), (d > 10).sum()), np.flatnonzero(d > 10)[:30])
Q = np.asarray(Image.open(sys.argv[3]).convert("RGB")).reshape(-1, 3).astype(float).mean(1); t = np.arange(n)
c = max(np.arange(-1.5, 1.5, .05), key=lambda c: np.corrcoef(a[:n], Q[np.clip(np.floor(38 * t / 30 + c).astype(int), 0, None)])[0, 1]); i = np.floor(38 * t / 30 + c).astype(int); ok = (i > 0) & (i < 49999); A = np.polyfit(Q[i[ok]], a[:n][ok], 1)
q = lambda j: A[0] * Q[np.clip(j, 0, 60000)] + A[1]; e, l, r = q(i), q(i - 1), q(i + 1); far = ok & (abs(e - l) >= 25) & (abs(e - r) >= 25)
def other(x): return np.minimum(abs(x - l), abs(x - r)) < abs(x - e)
D = abs(a[:n] - b[:n]) > 10; u = (far & D & other(b[:n]) & ~other(a[:n])).sum(); v = (far & D & other(a[:n]) & ~other(b[:n])).sum()
print(f"3b. c = {c:.2f}; frames counted {far.sum()}; another pixel in the MP4 only: {u}, in the WebM only: {v}; mark {'met' if u - v > 3 * np.sqrt(u + v) else 'missed'}; pixel by the WebM is a neighbour's in {(far & other(a[:n])).sum()}, by the MP4 in {(far & other(b[:n])).sum()}")
rng = np.random.default_rng(1); s = rng.choice(n, 2000, replace=False); R = w[s].astype(float) - mw[s][:, None, None]; T = m[s].astype(float) - mm[s][:, None, None]
def like(R, T): return ((R * T).sum((1, 2, 3)) / np.sqrt((R * R).sum((1, 2, 3)) * (T * T).sum((1, 2, 3)) + 1e-6)).mean()
x = like(R, T); z = [like(R, T[rng.permutation(2000)]) for _ in range(100)]; print(f"3c. spread inside a frame: WebM {np.sqrt((R ** 2).mean()):.2f}, MP4 {np.sqrt((T ** 2).mean()):.2f} levels; likeness of the detail {x:.4f}, frames mixed up to {max(z):.4f}")
pv = np.r_[0, s - 1].clip(0)[1:]; P = mw[pv] - mw[s]  # does the detail follow the frame before
ks = lambda Z: np.corrcoef(np.sqrt((Z ** 2).mean((1, 2, 3))), abs(P).mean(1))[0, 1]; print(f"   (described only) spread inside a frame against the step from the frame before: WebM {ks(R):.2f}, MP4 {ks(T):.2f}; first frames of the video, spread: WebM {[round(float(f.std()), 1) for f in w[:5]]}, MP4 {[round(float(f.std()), 1) for f in m[:5]]}")
