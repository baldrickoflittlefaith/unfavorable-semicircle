"""python -B second_check.py > second_check.txt : DELOCK, written apart from the other programs: single frames only, no fitting of layers.
If a frame is STILL x MOVING, the logarithm of one state less that of the state before holds only the moving layer. 1. Does this difference slide by one step? 2. The still layer is the average of the logarithms; is the moving layer the same picture, and where?"""
import subprocess, sys, numpy as np
V = sys.argv[1] if len(sys.argv) > 1 else "../../one-offs/first-channel/♐DELOCK-NtbGMcq_dbo.mp4"
f = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", V, "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 100, 100, 3)
d = np.abs(np.diff(f.astype(int), axis=0)).mean((1, 2, 3)); n = np.arange(1, len(f)); cut = n[(d >= 6) & (n % 3 == 2)]; mid = (np.r_[0, cut] + np.r_[cut, len(f)]) // 2; X = np.log(f[mid].astype(float) + 6)
white = (f[mid].min(3) > 90).any(0); near = np.zeros_like(white)
for y in range(-3, 4):
    for x in range(-3, 4): near |= np.roll(white, (y, x), (0, 1))
ok = ~near; ok[:4] = ok[-4:] = False; ok[:, :4] = ok[:, -4:] = False; print(len(mid), "states,", ok.sum(), "pixels")
c = lambda a, b: np.mean([np.corrcoef(a[:, k], b[:, k])[0, 1] for k in range(3)])
def at(a, b, dy, dx):                                          # a moved by dy, dx against b
    y, x = np.nonzero(ok); u = (y - dy >= 0) & (y - dy < 100) & (x - dx >= 0) & (x - dx < 100); y, x = y[u], x[u]; u = ok[y - dy, x - dx]; y, x = y[u], x[u]; return c(a[y - dy, x - dx], b[y, x]) if len(y) > 700 else -1
R = np.diff(X, axis=0); hit = []; z = []
for i in range(len(R) - 1): s = {(dy, dx): at(R[i], R[i + 1], dy, dx) for dy in range(-6, 7) for dx in range(-6, 7)}; b = max(s, key=s.get); hit.append(b); z.append((s[b], s[0, 0], max(v for k, v in s.items() if abs(k[0] - b[0]) > 1 or abs(k[1] - b[1]) > 1)))
z = np.array(z); print("1. best shift of the difference (down, right):", {h: hit.count(h) for h in sorted(set(hit))}, "| likeness, middle:", z[:, 0].mean().round(3), "unmoved", z[:, 1].mean().round(3), "best elsewhere", z[:, 2].mean().round(3))
P = X.mean(0); D = np.zeros_like(P); D[3:] = P[:-3] - P[3:]; print("2. the last states against the still layer (moving layer as a displaced copy of it): state, best place (down, right), likeness, next best away from it, best when turned by 180 degrees")
for i in (70, 75, 80, 85):
    s = {(dy, dx): at(D, R[i], dy, dx) for dy in range(-20, 61) for dx in range(-10, 61)}; b = max(s, key=s.get); t = max(at(D[::-1, ::-1], R[i], dy, dx) for dy in range(-40, 41, 1) for dx in range(-40, 41, 1)); print("  ", i + 1, b, round(s[b], 3), round(max(v for k, v in s.items() if max(abs(k[0] - b[0]), abs(k[1] - b[1])) > 3), 3), round(t, 3))
