"""python -B rapid.py PACKEDFOLDER > rapid.txt: where do the two channels of RAPID's packed MP4 differ? And how does BROTHER 31's packed WebM differ from the other copies?"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); from lib import *
S = Path(sys.argv[1]) / "Second YouTube"; P = Path(__file__).resolve().parents[2]; db = lambda v: 10 * np.log10(v + 1e-20)
f = str(S / "♐RAPID.mp4"); w = str(next((P / "one-offs/second-channel").glob("*RAPID*"))); print("second | left dB | right dB | L-R dB | largest L-R | L with R | WebM with L | with R | with L+R")
for t0, n in ((0, 60), (8270, 64)):
    x = sound_(f, t0, n, 2); y = sound_(w, t0, n, 1)[:, 0]; d0 = line_up(x[R * 1:R * 4].sum(1) if t0 == 0 else x[(n - 14) * R:(n - 5) * R].sum(1), y[:R * 5] if t0 == 0 else y[(n - 15) * R:(n - 4) * R], R)[1]; k = round(d0)
    for i in range(0, n - 1):
        a = x[i * R:(i + 1) * R]; s = i * R + k; b = y[max(s, 0):s + R]; 
        if (a ** 2).mean() < 1e-7 or len(b) < R: continue
        c = lambda p, q: float(p @ q / np.sqrt((p @ p) * (q @ q) + 1e-12)); D = a[:, 0] - a[:, 1]
        print(t0 + i, *(f"{db((v ** 2).mean()):.1f}" for v in (a[:, 0], a[:, 1], D)), f"{abs(D).max():.3f}", *(f"{q:.4f}" for q in (c(a[:, 0], a[:, 1]), c(b, a[:, 0]), c(b, a[:, 1]), c(b, a.sum(1)))), sep=" | ")
A = str(next((P / "archive-org/unfavorablesemicircle_201912/youtube2").glob("*BROTHER 31-*"))); B = str(S / "BROTHER series/♐BROTHER 31.webm")
for t in range(5, 350, 30):
    a = sound_(A, t, 10, 2); b = sound_(B, t - 1, 12, 2); print("BROTHER 31 at", t, *(f"{'LR'[c]} {line_up(a[:, c], b[:, c], R)[1] / R * 1000:.2f} ms {line_up(a[:, c], b[:, c], R)[2]:.4f}" for c in (0, 1)))
