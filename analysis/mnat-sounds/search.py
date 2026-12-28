"""Claim A: which place of which music, stretched to a drone and overloaded, gives the three sounds of season 21?
Usage: python -B search.py WORK > search.txt     (WORK: s21-*.wav delock.wav redloc.wav retio.wav loyal.wav other/{r,h}*.wav, all 44,100 Hz mono). Under 1 GB."""
import sys, glob, subprocess, os, numpy as np
from scipy.io import wavfile
from scipy.signal import welch
W = sys.argv[1]; SR = 44100; B = 8192; HOP = .05; LENS = (.25, .5, 1.0)
rd = lambda f: wavfile.read(f)[1] / 32768.
f = np.fft.rfftfreq(B, 1 / SR); keep = (f >= 150) & (f <= 2200); rg0 = np.random.default_rng(7)
def shape(x): p = welch(x, SR, "hann", B, B // 2)[1][keep]; return 10 * np.log10(p / p.max() + 1e-6)
def over(d, rms=.46):           # overload at full scale until the level is rms (that of the clips)
    d = d / d.std(); lo, hi = .05, 50.
    for _ in range(14):
        g = (lo * hi) ** .5; r = np.clip(g * d, -1, 1).std(); lo, hi = (g, hi) if r < rms else (lo, g)
    return np.clip(g * d, -1, 1)
N = 2 ** 17; PH = np.exp(2j * np.pi * rg0.random(N // 2 + 1)); q = np.fft.rfftfreq(N, 1 / SR)
def drone(w):                   # a window's power spectrum with random phases, 3 s, then overloaded
    n = len(w); M = np.abs(np.fft.rfft(w * np.hanning(n), N)); M[q < 20] = 0; M[q > 9000] = 0; return over(np.fft.irfft(M * PH, N))
def speed(x, c): r = 2 ** (c / 1200); return np.interp(np.arange(0, len(x) - 1, r), np.arange(len(x)), x)   # c cents higher
def table(x):                   # shapes of every place, (place, window)
    out = []; at = []
    for L in LENS:
        n = int(L * SR); w0 = x.std() * .1
        for s in np.arange(0, len(x) - n, int(HOP * SR)):
            w = x[s:s + n]
            if w.std() < w0: continue
            out.append(shape(drone(w))); at.append((s / SR + L / 2, L))
    return np.array(out, "f4"), at
def score(T, c): a = T - T.mean(1, keepdims=True); b = c - c.mean(); return a @ b / np.sqrt((a ** 2).sum(1) * (b ** 2).sum())
CL = sorted(glob.glob(W + "/s21-*.wav")); C = [shape(rd(c)) for c in CL]; nm = [c[-10:-4] for c in CL]
if __name__ == "__main__":
    print("clips:", nm, "| likeness with each other:", [round(float(np.corrcoef(C[i], C[j])[0, 1]), 3) for i, j in ((0, 1), (0, 2), (1, 2))])
    D = rd(W + "/delock.wav"); T, at = table(D); mid = np.array([a[0] for a in at]); print(len(at), "places and windows in DELOCK\n\nDELOCK, best places (middle, window, score); next best more than 1 s away")
    for n, c in zip(nm, C):
        s = score(T, c); o = np.argsort(-s); b = o[0]; far = np.array([abs(mid[i] - mid[b]) > 1 for i in o]); k = o[far][:4]
        print(f"  {n}: {mid[b]:.2f} s, {at[b][1]} s, {s[b]:.3f} | elsewhere", ", ".join(f"{mid[i]:.2f}: {s[i]:.3f}" for i in k), f"| middle of all places {np.median(s):.3f}")
    np.savez(W + "/delock_table.npz", T=T, at=np.array(at), S=np.array([score(T, c) for c in C]))
    print("\nA1. PLANTED: a 0.5 s window of DELOCK, 4 s, overloaded, saved as AAC at 97 kbit/s"); rg = np.random.default_rng(3); ok = 0
    for i in range(10):
        s = int(rg.uniform(1, len(D) / SR - 2) * SR); w = D[s:s + SR // 2]; h = 5512; out = np.zeros(200000)
        for p in range(0, len(out) - 2 * h, h):
            o = int(rg.integers(0, 2)) ; g = w[-2 * h:] if p > 100000 else w[(p // h) * 60:(p // h) * 60 + 2 * h]; out[p:p + 2 * h] += np.fft.irfft(np.abs(np.fft.rfft(g * np.hanning(2 * h))) * np.exp(2j * np.pi * rg.random(h + 1)), 2 * h) * np.hanning(2 * h)
        z = over(out[h:h + 4 * SR]); a = subprocess.run("ffmpeg -nostdin -v error -f f32le -ar 44100 -ac 1 -i - -c:a aac -b:a 97k -f adts - | ffmpeg -nostdin -v error -i - -f f32le -ac 1 -ar 44100 -", shell=True, input=z.astype("f4").tobytes(), capture_output=True).stdout
        sc = score(T, shape(np.frombuffer(a, "f4"))); b = int(sc.argmax()); hit = abs(mid[b] - s / SR - .25) <= .25; ok += hit; print(f"   planted {s / SR + .25:.2f}, found {mid[b]:.2f}, {sc[b]:.3f}", "" if hit else "MISSED")
    print("  ", ok, "of 10")
    print("\nA3. DELOCK played at other speeds: best score at each, cents", flush=True); near = [(c, table(speed(D[:int(60 * SR)], c))[0]) for c in range(-100, 101, 10)]
    for n, c in zip(nm, C): print(f"   {n}:", " ".join(f"{k:+d}:{score(t, c).max():.3f}" for k, t in near), flush=True)
    del near
    for k in range(-600, 601, 50):
        if abs(k) <= 100: continue
        t = table(speed(D, k))[0]; print(f"   {k:+d}: ", " ".join(f"{score(t, c).max():.3f}" for c in C), flush=True)
