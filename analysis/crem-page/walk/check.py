"""check.py CREM.webm : the figures under "Picture and sound" on CREM's page. Needs ffmpeg and numpy"""
import subprocess, sys, numpy as np
run = lambda *a: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", sys.argv[1], *a, "-"], capture_output=True, check=True).stdout
x = np.frombuffer(run("-ac", "2", "-ar", "44100", "-f", "f32le"), np.float32).reshape(-1, 2); on = np.where(np.abs(x).max(1) > 0)[0]
print(f"sound: {len(x) / 44100:.2f} s; first sample that is not zero {on[0] / 44100:.2f} s, last {on[-1] / 44100:.2f} s; loudest {np.abs(x).max():.3f}")
print(f"likeness of the two channels to 0:41: {np.corrcoef(x[:41 * 44100].T)[0, 1]:.3f}")
F = np.frombuffer(run("-f", "rawvideo", "-pix_fmt", "rgb24"), np.uint8).reshape(-1, 32, 32, 3).astype(int); g = F[..., 1]
print(f"picture: {len(F)} frames, 32 x 32; largest difference between red, green and blue {np.ptp(F, axis=3).max()}")
d = np.abs(np.diff(g, axis=0)).max((1, 2)) > 16; print(f"last change of more than 16: {np.where(d)[0][-1] / 30:.1f} s; changes in each 10 s:", [int(d[k:k + 300].sum()) for k in range(0, 2816, 300)])
print("share of dark pixels in each 10 s:", [round(float((g[k:k + 300] < 128).mean()), 2) for k in range(0, 2816, 300)])
