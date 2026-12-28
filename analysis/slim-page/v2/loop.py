"""Does the left side of SLIM 1 repeat less exactly than that of SLIM 0? Likeness of each 10 seconds with the sound 1.9 and 3.8 s later, at 44,100 samples a second (whole samples).   nice PYTHON -B analysis/slim-page/v2/loop.py > analysis/slim-page/v2/loop.txt"""
import glob, subprocess, numpy as np
for i in (0, 1):
    f = glob.glob(f"archive-org/unfavorablesemicircle_201912/youtube2/*SLIM {i}-*.webm")[0]; x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").reshape(-1, 2)[:, 0].astype(float); n = 441000
    for lag in (83790, 167580): print(f"SLIM {i} left, {lag / 44100:.1f} s later:", [(t, round(float(np.corrcoef(x[t * 44100:][:n], x[t * 44100 + lag:][:n])[0, 1]), 3)) for t in range(0, 700, 20)])
