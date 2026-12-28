"""Where does each sound really start and end? From DEPTH's own copies only. python3 -I edges.py VIDEO CLIPS.npz SND.npz OUT.npz [left]"""
import sys, subprocess, numpy as np
R = 44100; z, s = np.load(sys.argv[2]), np.load(sys.argv[3]); lab = s["label"]; S = lab.max() + 1
raw = subprocess.run(["ffmpeg", "-v", "error", "-threads", "1", "-i", sys.argv[1], "-vn", *(["-af", "pan=mono|c0=c0"] if len(sys.argv) > 5 else ["-ac", "1"]), "-ar", str(R), "-f", "s16le", "-"], capture_output=True).stdout
a = np.r_[np.frombuffer(raw, np.int16), np.zeros(R * 4, np.int16)]; st = (z["start"] * R / 30).astype(int)
A, T, M = int(.3*R), int(1.7*R), int(.16*R); nf = 1 << 18; PRE, L = int(.5*R), int(3.4*R); h = 44; med = []; ag = []; lags = []
for j in range(S):
    m = [i for i in np.flatnonzero(lab == j) if st[i] > R][:40]; base = a[st[m[0]]:st[m[0]] + 4*R].astype(np.float32); F = np.conj(np.fft.rfft(base[A:A+T], nf)); st2 = []
    for i in m:
        y = a[st[i]:st[i] + 4*R].astype(np.float32); x = np.fft.irfft(np.fft.rfft(y[A-M:A+T+M], nf) * F, nf)[:2*M]; p = st[i] + int(x.argmax()) - M; st2.append(a[p-PRE:p-PRE+L].astype(np.float32)); lags.append((i, j, p))
    st2 = np.array(st2); av = np.median(st2, 0); n = L // h; d = np.abs(st2 - av).mean(0)[:n*h].reshape(n, h).mean(1); g = np.abs(av[:n*h]).reshape(n, h).mean(1)
    med.append(av); ag.append((d, g))
ag = np.array(ag); np.savez(sys.argv[4], med=np.array(med), dis=ag[:, 0], lev=ag[:, 1], lags=np.array(lags), PRE=PRE)
