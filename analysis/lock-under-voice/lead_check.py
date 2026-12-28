"""lead_check.py : check by the lead, own code. 1. Right side, 20 to 300 Hz, the four pauses (seconds 26.25-27.25, 28.2-29.15, 30.25-31.05, 32.25-33.2): every pause is laid on every other pause and on itself. Which single repeat length, 15,000 to 60,000 samples, makes places a whole number of repeats apart alike?
Said beforehand: the best length lies within 10 samples of 35,516 or a multiple of it, with a mean likeness over 0.8; lengths not near it or its thirds stay under 0.6.
2. Three equal parts: the same at a third of the length (11,839), where only a coarse likeness is expected if the three pulses differ."""
import subprocess, numpy as np
from scipy.signal import butter, sosfiltfilt
sr = 48000; x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-t", "60", "-i", "one-offs/first-channel/♐LOCK-P5VLrA8M-Y8.mkv", "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2)
for side, nm in ((1, "right"), (0, "left")):
    y = sosfiltfilt(butter(3, [20, 300], "band", fs=sr, output="sos"), x[:, side].astype(float))[::16]; r = sr/16; P = [(26.25, 27.25), (28.2, 29.15), (30.25, 31.05), (32.25, 33.2)]; ok = np.zeros(len(y), bool)
    for a, b in P: ok[int(a*r):int(b*r)] = True
    D = np.arange(300, int(7*r)); C = np.full(len(D), np.nan); N = np.zeros(len(D))
    for i, d in enumerate(D):
        m = ok[:-d] & ok[d:]
        if m.sum() > 600: a, b = y[:-d][m], y[d:][m]; C[i] = a@b/np.sqrt((a@a)*(b@b)); N[i] = m.sum()
    L = np.arange(15000, 60001, 8)/16; S = []
    for l in L:
        k = np.round(np.arange(1, int(D[-1]/l)+1)*l).astype(int)-300; k = k[(k >= 0) & (k < len(C))]; v = C[k]; w = N[k]; g = np.isfinite(v); S.append((v[g]*w[g]).sum()/w[g].sum() if g.sum() >= 2 else np.nan)
    S = np.array(S); o = np.argsort(-np.nan_to_num(S, nan=-9)); print(nm, "best lengths", [(int(L[i]*16), round(float(S[i]), 3)) for i in o[:3]]); far = np.abs(L*16-35516) > 400; far &= np.abs(L*16-35516*4/3) > 400; far &= np.abs(L*16-35516*2/3) > 400; far &= np.abs(L*16-35516/2) > 400; far &= np.abs(L*16-35516*5/3) > 400; print("   best length not near it or its parts", round(float(np.nanmax(S[far])), 3), "at", int(L[far][np.nanargmax(S[far])]*16))
