"""The lead's own check. If a sound was stretched by overlapping pieces laid down every 5,160 samples, each piece repeats most of the one before, moved by 5,160 less one step
through the original. Cuts the sound at guessed spacings, and asks how exactly each stretch is found again a piece later. python3 -B analysis/stretching/lead_check.py FILE START..."""
import sys, subprocess, numpy as np
f = sys.argv[1]; print(f.split("/")[-1])
for st in map(float, sys.argv[2:]):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(st), "-t", "30", "-i", f, "-map", "0:a:0", "-af", "pan=mono|c0=c0", "-ar", "44100", "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
    n = 600; lagmax = 5200; T = np.arange(6000, len(x) - n - lagmax, 430); lag = []; sc = []
    for t in T:
        a = x[t:t+n] - x[t:t+n].mean(); s = x[t+2500:t+n+lagmax]; F = 8192; c = np.fft.irfft(np.fft.rfft(s, F) * np.fft.rfft(a, F).conj())[:len(s) - n]; cs = np.r_[0, np.cumsum(s * s)]; e = np.sqrt(cs[n:n+len(c)] - cs[:len(c)]) * np.linalg.norm(a) + 1e-9
        q = c / e; k = int(q.argmax()); lag.append(k + 2500); sc.append(q[k])
    lag = np.array(lag); sc = np.array(sc); ok = sc > .97; best = []
    for P in range(4000, 6500, 1):   # does being an exact repeat depend on the place within a period P?
        ph = np.exp(2j * np.pi * T / P); best.append(abs((ph * (sc - sc.mean())).mean()) / sc.std())
    best = np.array(best); P = 4000 + int(best.argmax())
    print(f"  {st:.0f} s: exact repeats in {ok.mean():.0%} of places, median distance {np.median(lag[ok]) if ok.any() else 0:.0f}; how good the repeats are comes and goes with a period of {P} samples (strength {best.max():.3f}, typical {np.median(best):.3f})" + (f"; slowing {5160 / (5160 - np.median(lag[ok])):.1f} times" if ok.any() and np.median(lag[ok]) < 5160 else ""))
