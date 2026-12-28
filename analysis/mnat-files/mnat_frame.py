"""Claim B: mnat's two drawings, read off mnat's video frame, against the cleaned layers of the wiki page. No copy of the frame is kept.
usage, from the project folder: PYTHON -B analysis/mnat-files/mnat_frame.py SECONDS"""
import subprocess, sys, numpy as np
f = subprocess.run(["ffmpeg", "-v", "error", "-ss", sys.argv[1], "-i", "sources/discord-mnat/02_FULL_Compiled_Code_As_Sound.mp4", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
f = np.frombuffer(f, "u1").reshape(720, 1280, 3).astype(int); lum = f.max(2)
L = {n: np.load(f"analysis/season15/files/jpeg/{k}_refine.npy").reshape(128, 128, -1)[..., 0] > 0 for n, k in (("62963", "caf5ccfe"), ("7965", "d7eb3980"))}
B = {"62963": (661, 911), "7965": (959, 1209)}; y0, y1 = 218, 468; R = {}                       # the two squares of 250 points, measured on the frame
for n, (x0, x1) in B.items():
    Y = (y0 + (np.arange(128) + .5) * (y1 - y0) / 128).astype(int); X = (x0 + (np.arange(128) + .5) * (x1 - x0) / 128).astype(int); R[n] = lum[np.ix_(Y, X)] > 110
    print(n, "share of ones", round(float(R[n].mean()), 3), "with our layer of the same clip", round(float((R[n] == L[n]).mean()), 4), "moved by 16 rows", round(float((R[n] == np.roll(L[n], 16, 0)).mean()), 4), "by 16 columns", round(float((R[n] == np.roll(L[n], 16, 1)).mean()), 4), "with the other", round(float((R[n] == L[[m for m in L if m != n][0]]).mean()), 4))
if len(R) == 2: a, b = R.values(); print("mnat's two drawings with each other", round(float((a == b).mean()), 4))
