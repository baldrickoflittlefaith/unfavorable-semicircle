"""Does the text explain the DC offset? Mean of the noise and of the 21 characters.  nice PYTHON -B analysis/dual-page/offset.py > analysis/dual-page/offset.txt"""
import subprocess, glob, numpy as np
S = "THERE IS ALWAYS MORE "; m = np.mean([ord(c) for c in S]); print("mean of the 21 characters %.2f, that is %.2f under 128" % (m, 128 - m))
for name, f in (("DUAL 5, MP4", "viewer/mp4/series/dual-5.mp4"), ("DUAL 0, WebM", glob.glob("archive-org/unfavorablesemicircle_201912/youtube2/♐DUAL 0-*.webm")[0])):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-t", "480", "-i", f, "-vn", "-af", "pan=mono|c0=c0", "-ar", "2000", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, "<f4").astype(float)
    n = x[int(170 * 2000):int(170 * 2000 + 80 * 1.190545 * 2000)].mean(); u = [x[int(a * 2000):int(b * 2000)].mean() for a, b in ((298.6, 299.4), (319.7 - 8.3, 319.7 - 7.2))]
    unit = (u[0] - u[1]) / (84 - 65); zero = u[0] - unit * (84 - 128); print(f"{name}: noise {n:.4f}; T held at {u[0]:.4f}, A at {u[1]:.4f}, so one step is {unit:.5f}; noise expected from the text {-(128 - m) * unit:.4f}")
