"""Part 2d of CHECKS.txt, third file: analysis/mnat-files/search.py with the pieces of the unexplained parts only (right side, 4 s every 4 s).
usage: PYTHON -B search.py a.f32 FILE OUT.tsv [plain|scrambled] [rates]   (a.f32: ffmpeg -i VIDEO -map 0:a:0 -f f32le a.f32)"""
import sys, numpy as np
from scipy import signal, fft
a = np.memmap(sys.argv[1], "<f4").reshape(-1, 2); F = np.fromfile(sys.argv[2], "u1").astype("f4"); kind = sys.argv[4] if len(sys.argv) > 4 else "plain"
rates = [int(r) for r in sys.argv[5].split(",")] if len(sys.argv) > 5 else [5000, 2500, 10000, 1250, 2400, 1200, 4800]
if kind == "scrambled": n = len(F) // 64 * 64; F = F[:n].reshape(-1, 64)[:, ::-1].ravel()
D = np.diff(F); D = np.append(D, 0).astype("f4"); BL = 1 << 18; out = open(sys.argv[3], "w")
c2 = np.concatenate([[0], np.cumsum(D.astype("f8") ** 2)])
def read(ch, t, rate, sec=4.0, phase=0.0):
    i0 = int((t - .5) * 44100); i0 = max(i0, 0); x = np.array(a[i0:int((t + sec + .5) * 44100), ch], float); x = signal.sosfiltfilt(signal.butter(6, min(.45 * rate, 21000), "low", fs=44100, output="sos"), x)
    p = (t + (np.arange(int(sec * rate) + 1) + phase) / rate) * 44100 - i0; return np.diff(np.interp(p, np.arange(len(x)), x))
if __name__ == "__main__":
    T = [t for a_, b_ in ((201, 280), (548, 628), (668, 687), (832, 866), (1191, 1318)) for t in range(a_, b_ - 3, 4)]
    P = [(ch, r, t, d, ph) for ch in (1,) for r in rates for t in T for d in (1, -1) for ph in (0, .5)]
    best = {q: (0, -1) for q in P}; X = {}
    for ch, r, t, d, ph in P:
        x = read(ch, t, r, phase=ph)[::d].astype("f4"); x = -x if d < 0 else x; X[ch, r, t, d, ph] = x / np.sqrt((x @ x) + 1e-12)
    m = max(len(x) for x in X.values()); L = {q: len(x) for q, x in X.items()}; Q = {q: np.conj(fft.rfft(x, BL)) for q, x in X.items()}; del X
    for s in range(0, len(D), BL - m):
        f = fft.rfft(D[s:s + BL], BL)
        for q in P:
            k = min(BL - m, len(D) - s - L[q])
            if k <= 0: continue
            r = fft.irfft(f * Q[q], BL)[:k]; e = c2[s + L[q]:s + L[q] + k] - c2[s:s + k]; r = r / np.sqrt(np.maximum(e, L[q] * 100.0)); i = int(r.argmax())
            if r[i] > best[q][0]: best[q] = (float(r[i]), s + i)
    for q in P: print(*q, round(best[q][0], 4), best[q][1], sep="\t", file=out)
