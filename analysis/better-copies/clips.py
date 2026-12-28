"""Makes the listening copies of BRINE 8 and 2 with the hiss taken away, from both formats: right side less a constant times the left, nothing else changed but loudness. Run from the project folder."""
import subprocess, glob, numpy as np
D = "archive-org/unfavorable-semicircle-archive/extracted-brine-mp4/"; O = "analysis/better-copies/"
for n, a, d in ((8, 98.3, 7.8), (2, 104.4, 6.0)):
    for kind, f in (("mp4", D + f"♐BRINE {n}.mp4"), ("webm", glob.glob(f"brine/BRINE {n}-*.webm")[0])):
        r = lambda s, t: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(s), "-t", str(t), "-i", f, "-map", "0:a:0", "-ar", "44100", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2).T.astype(float)
        q = r(20, 20); g = (q[0] @ q[1]) / (q[0] @ q[0]); b = r(a, d); y = b[1] - g * b[0]; y = (y * .35 / np.abs(y).max()).astype("<f4")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "-", "-af", "afade=t=in:d=0.05", "-b:a", "128k", O + f"brine-{n}-freed-{kind}.mp3"], input=y.tobytes())
