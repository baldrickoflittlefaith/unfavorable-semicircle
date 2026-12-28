"""MOTH's four sound files at every half minute of the second stretch and in the opening: 5 seconds each, both channels, 44,100 samples a second. MOTH 5 is moved by 1,024 samples.
Run from the project folder: OMP_NUM_THREADS=1 nice python3 -B analysis/moth-page/walk/same_sound.py > analysis/moth-page/walk/same_sound.txt"""
import glob, subprocess, numpy as np
F = {k: glob.glob(f"archive-org/unfavorablesemicircle_201912/youtube2/*MOTH {k}-*")[0] for k in (0, 5, 47, 55)}
def read(k, at, long): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(at), "-t", str(long), "-i", F[k], "-map", "0:a:0", "-ac", "2", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").reshape(-1, 2)
A = {k: (read(k, 0, 15), read(k, 6900, 680)) for k in F}; n = 5 * 44100
for k in (5, 47, 55):
    s = 1024 if k == 5 else 0; r = []
    for part, starts in ((0, (1, 8)), (1, range(2, 670, 30))):
        x, y = A[0][part], A[k][part]
        for t in starts: i = t * 44100; r += [np.corrcoef(x[i:i + n, c], y[i + s:i + s + n, c])[0, 1] for c in (0, 1)]
    x = A[0][1]; w = [np.corrcoef(x[t * 44100:t * 44100 + n, 0], A[k][1][(t + 40) * 44100:(t + 40) * 44100 + n, 0])[0, 1] for t in range(2, 620, 30)]
    print(f"MOTH 0 and {k}: {len(r) // 2} places in 2 channels, likeness {min(r):.4f} to {max(r):.4f}; 40 seconds away {min(w):.2f} to {max(w):.2f}")
