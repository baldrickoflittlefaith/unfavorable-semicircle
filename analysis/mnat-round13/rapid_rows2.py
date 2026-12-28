"""Test 20b of CHECKS.txt. nice PY -B analysis/mnat-round13/rapid_rows2.py RAPID.mp4 > analysis/mnat-round13/rapid_rows2.txt   (from the project folder)"""
import sys, subprocess, numpy as np; rng = np.random.default_rng(21)
b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", sys.argv[1], "-map", "0:v:0", "-fps_mode", "passthrough", "-vf", "crop=iw/2:ih/2,scale=1:1:flags=area", "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout; x = np.frombuffer(b, np.uint8).astype(float); A = x[: len(x) // 500 * 500].reshape(-1, 500); D = np.arange(-70, 71)
def like(B):
    o = []
    for d in D:
        a, b = (B[1:, :76 - d], B[:-1, d:]) if d >= 0 else (B[1:, -d:], B[:-1, :76 + d]); a = a - a.mean(); b = b - b.mean(); o.append((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum() + 1e-9))
    return np.array(o)
for a in range(0, 414, 23):
    B = A[a:a + 23, 1:77]
    if B.std() < 2: print(f"rows {a} to {a+22}: nearly even"); continue
    r = like(B); S = np.array([like(B[rng.permutation(len(B))]) for _ in range(300)]); m, s = S.mean(0), S.std(0); z = (r - m) / s; lim = np.quantile(((S - m) / s).max(1), .99); o = np.argsort(z)[::-1][:5]
    print(f"rows {a} to {a+22}: best moves {[(int(D[i]), round(float(z[i]), 1)) for i in o]}; limit {lim:.1f}; at 55: {z[D == 55][0]:.1f}", flush=True)
