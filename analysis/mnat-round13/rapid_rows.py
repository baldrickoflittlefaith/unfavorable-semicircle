"""Test 20 of CHECKS.txt: does the step of 55 go on below row 22 of RAPID's bar? nice PY -B analysis/mnat-round13/rapid_rows.py RAPID.mp4 > analysis/mnat-round13/rapid_rows.txt   (from the project folder)"""
import sys, subprocess, glob, numpy as np; rng = np.random.default_rng(20)
def px(f): b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-t", "900", "-i", f, "-map", "0:v:0", "-fps_mode", "passthrough", "-vf", "crop=iw/2:ih/2,scale=1:1:flags=area", "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout; return np.frombuffer(b, np.uint8).astype(float)
def step(B, d):
    a, b = (B[1:, :76 - d], B[:-1, d:]) if d >= 0 else (B[1:, -d:], B[:-1, :76 + d]); return np.abs(a - b).mean(), -np.corrcoef(a.ravel(), b.ravel())[0, 1]
for lab, f in (("MP4", sys.argv[1]), ("WebM", glob.glob("one-offs/second-channel/*RAPID-*")[0])):
    x = px(f); print(lab, len(x), "frames read")
    for first in (0, 1):
        A = x[first:][: (len(x) - first) // 500 * 500].reshape(-1, 500)
        for a, b in ((0, 23), (22, 46), (23, 46)):
            B = A[a:b, 1:77]; D = np.arange(-64, 65); M = np.array([step(B, d) for d in D]); s = M[D == 55][0]; r = [int((M[:, k] < s[k]).sum()) + 1 for k in (0, 1)]; S = np.array([step(B[rng.permutation(len(B))], 55) for _ in range(5000)]); print(f"   first frame {first}, rows {a} to {b-1}: step 55: difference {s[0]:.1f}, rank {r[0]}; likeness {-s[1]:.3f}, rank {r[1]} of 129; orders as good {(S[:, 0] <= s[0]).mean():.4f} and {(S[:, 1] <= s[1]).mean():.4f}; best moves {D[np.argsort(M[:, 0])[:4]].tolist()} and {D[np.argsort(M[:, 1])[:4]].tolist()}")
