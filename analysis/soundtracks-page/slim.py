"""How alike SLIM's two soundtracks are, channel by channel: likeness of 10 s at nine places, each allowed to slide 0.25 s. Run from the project folder: nice python3 -B analysis/soundtracks-page/slim.py > analysis/soundtracks-page/slim.txt"""
import glob, subprocess, numpy as np
Y = "archive-org/unfavorablesemicircle_201912/youtube2/"; R = 4000
def cut(f, t, c): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(t), "-i", f, "-t", "10", "-map", "0:a:0", "-af", f"pan=mono|c0=c{c},aresample={R}", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, "<f4").astype(float)
def like(x, y):
    m = 1000; x = x[m:-m] - x[m:-m].mean(); return max((np.corrcoef(x, y[j:j + len(x)])[0, 1], (j - m) / R) for j in range(2 * m))
a, b = (glob.glob(Y + f"*SLIM {i}-*")[0] for i in (0, 1))
for n, p, q in (("SLIM 0 left, SLIM 1 left", 0, 0), ("SLIM 0 right, SLIM 1 right", 1, 1), ("SLIM 0 left, SLIM 1 right", 0, 1), ("SLIM 0 right, SLIM 1 left", 1, 0)): print(n, " ".join("%.2f@%+.3f" % like(cut(a, t, p), cut(b, t, q)) for t in range(30, 720, 80)))
