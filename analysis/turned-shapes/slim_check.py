"""Separate check of SLIM 0 against SLIM 3, from the videos themselves.   python slim_check.py VIDEO_A VIDEO_B
The colour of a frame is the average of its middle. For every offset, the 3x3 table of how the colours of one
video go with those of the other is made (by FFT); its size is the sum of its singular values, which no turn changes."""
import subprocess, sys
import numpy as np
def colours(video):
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vf", "crop=iw/2:ih/2,scale=1:1:flags=area,format=rgb24", "-fps_mode", "passthrough", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(out, np.uint8).reshape(-1, 3).astype(float)
A, B = colours(sys.argv[1]), colours(sys.argv[2])
print("frames", len(A), len(B))
def white(x): x = x - x.mean(0); return x / x.std(0)
def search(a, b):
    n = 1 << int(np.ceil(np.log2(len(a) + len(b)))); fa, fb = np.fft.rfft(a, n, axis=0), np.fft.rfft(b, n, axis=0)
    t = np.stack([np.fft.irfft(np.conj(fa[:, i]) * fb[:, j], n) for i in range(3) for j in range(3)], 1).reshape(n, 3, 3)
    lags = np.arange(n); lags[lags > n // 2] -= n
    shared = np.minimum(len(a), len(b) - lags) - np.maximum(0, -lags); ok = shared > 1000
    size = np.linalg.svd(t[ok], compute_uv=False).sum(1) / np.sqrt(shared[ok]); o = np.argsort(-size)[:4]
    return [(int(lags[ok][k]), round(float(size[k]), 1)) for k in o], int(ok.sum())
print("largest four (offset, size), forwards:", *search(white(A), white(B)))
print("second video backwards:", *search(white(A), white(B)[::-1]))
l = search(white(A), white(B))[0][0][0]; a = A[max(0, -l):]; b = B[max(0, l):]; m = min(len(a), len(b)); a, b = a[:m], b[:m]
h = m // 2; p, q = a[:h] - a[:h].mean(0), b[:h] - b[:h].mean(0); u, s, vt = np.linalg.svd(q.T @ p)
for name, R in (("turn or mirror", u @ vt), ("turn only", u @ np.diag([1, 1, np.linalg.det(u @ vt)]) @ vt)):
    x, y = a[h:] - a[h:].mean(0), b[h:] - b[h:].mean(0); k = (y @ R * x).sum() / (x ** 2).sum()
    print(name, "fitted on the first half; second half: correlation %.3f, scale %.2f, angle %.1f" % (np.corrcoef((y @ R).ravel(), x.ravel())[0, 1], k, np.degrees(np.arccos(np.clip((np.trace(R) * np.linalg.det(R) - 1) / 2, -1, 1)))), "determinant %.0f" % np.linalg.det(R))
