"""Do MOTH's four different sound files hold one recording? same.py finds too little sound at its five places, because MOTH is silent for most of its length.
Lists the seconds with sound in MOTH 0 (above -60 dB, 8 kHz, first 2 h 7 min), takes 10 seconds at five places among them, left and right, and looks for each in the other files within 0.25 s. Run from the project folder: nice python3 -B analysis/soundtracks-page/moth.py > analysis/soundtracks-page/moth.txt"""
import glob, subprocess, numpy as np
Y = "archive-org/unfavorablesemicircle_201912/youtube2/"; F = {i: glob.glob(Y + f"*MOTH {i}-*")[0] for i in (0, 5, 47, 55)}; R = 4000
p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-t", "7600", "-i", F[0], "-map", "0:a:0", "-af", "pan=mono|c0=c0,aresample=8000", "-f", "f32le", "-"], stdout=subprocess.PIPE); L = []
while b := p.stdout.read(32000): a = np.frombuffer(b[:len(b) // 4 * 4], "<f4"); L.append(a.std() > 1e-3)
L = np.array(L); e = np.flatnonzero(np.diff(np.r_[0, L, 0])); runs = [(a, b) for a, b in zip(e[::2], e[1::2]) if b - a >= 12]; print("stretches with sound in the left channel, 12 s or more, first and last second:", runs)
T = [r[0] + 1 for r in runs]; T = [T[i] for i in np.unique(np.linspace(0, len(T) - 1, 5).astype(int))]
def cut(f, t, c): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(t), "-i", f, "-t", "10", "-map", "0:a:0", "-af", f"pan=mono|c0=c{c},aresample={R}", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, "<f4").astype(float)
def like(x, y): m = 1000; x = x[m:-m]; return max((np.corrcoef(x, y[j:j + len(x)])[0, 1], (j - m) / R) for j in range(2 * m))
for i in (5, 47, 55):
    for c, n in ((0, "left"), (1, "right")): print(f"MOTH 0 and {i}, {n}:", "  ".join("%d s %.4f at %+.4f s" % (t, *like(cut(F[0], t, c), cut(F[i], t, c))) for t in map(int, T)))
