"""Test 10 of CHECKS.txt: are FORM 0 and FORM 1 one repeated cycle? nice PY -B analysis/mnat-round13/form_cycle.py > analysis/mnat-round13/form_cycle.txt   (from the project folder)"""
import subprocess, numpy as np; D = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/FORM series/♐FORM %d.mp4"
def px(i):
    f = D % i; w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(",").split(",")[:2])
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-map", "0:v:0", "-fps_mode", "passthrough", "-vf", f"crop={w//2}:{h//2},scale=1:1:flags=area", "-pix_fmt", "yuv444p", "-f", "rawvideo", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout; return np.frombuffer(b, np.uint8).reshape(-1, 3).astype(float)
P = [px(i) for i in range(3)]; print("frames", [len(p) for p in P]); W = 1664; s = [0, 699, 699 + 698]; co = lambda a, b: float(np.corrcoef(a, b)[0, 1])
R = [[p[a:a + W] for a in range((-o) % W, len(p) - W, W)] for p, o in zip(P, s)]; print("whole rows", [len(r) for r in R])
c = np.r_[np.arange(342, 1555)]
for i, j in ((0, 1), (1, 2), (0, 2)):
    n = min(len(R[i]), len(R[j])); A, B = np.array(R[i][:n]), np.array(R[j][:n]); print(f"FORM {i} and {j}, same row number: brightness, whole rows {co(A[...,0].ravel(), B[...,0].ravel()):.3f}; inside: U {co(A[:, c, 1].ravel(), B[:, c, 1].ravel()):.3f}, V {co(A[:, c, 2].ravel(), B[:, c, 2].ravel()):.3f}, mean miss of a colour {np.abs(A[:, c, 1:] - B[:, c, 1:]).mean():.2f}")
for i in range(3): A = np.array(R[i]); print(f"FORM {i}, neighbouring rows inside: U {co(A[:-1, c, 1].ravel(), A[1:, c, 1].ravel()):.3f}, V {co(A[:-1, c, 2].ravel(), A[1:, c, 2].ravel()):.3f}, mean miss {np.abs(A[:-1, c, 1:] - A[1:, c, 1:]).mean():.2f}; rows 20 apart {np.abs(A[:-20, c, 1:] - A[20:, c, 1:]).mean():.2f}")
