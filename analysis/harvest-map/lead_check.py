"""The lead's own check: is the long recording played from its start again and again, each time further? Takes the longest play as the template, finds every place where its first 20 s come,
then follows each place second by second (60 to 450 Hz, 1,000 samples a second) until the match stays under 0.5 for 8 s. python3 -B lead_check.py HARVEST.webm START"""
import sys, subprocess, numpy as np
sr = 1000; x = np.frombuffer(subprocess.run(["nice", "ffmpeg", "-v", "error", "-i", sys.argv[1], "-map", "0:a:0", "-af", "highpass=f=60,highpass=f=60,lowpass=f=450", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, np.float32); t0 = int(float(sys.argv[2]) * sr)
n = 20 * sr; F = 2 ** 26; cs = np.r_[0, np.cumsum(x.astype(float) ** 2)]; e = np.sqrt(cs[n:] - cs[:-n]) + 1e-9; q = e < .02 * np.median(e); T = x[t0:t0+n]; s = np.fft.irfft(np.fft.rfft(x, F) * np.fft.rfft(T, F).conj(), F)[:len(e)] / e / np.linalg.norm(T); s[q] = 0
P = []
while s.max() > .5: k = int(s.argmax()); P.append((k, float(s[k]))); s[max(0, k - n):k + n] = 0
print("best place left over: %.2f" % s.max())
for k, v in sorted(P):
    good = []; j = 0
    while k + (j + 2) * sr < len(x) and t0 + (j + 2) * sr < len(x) and j < 700:
        a, b = x[k+j*sr:k+(j+2)*sr], x[t0+j*sr:t0+(j+2)*sr]; c = float(a @ b) / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-9); good.append(c > .5)
        if len(good) >= 8 and not any(good[-8:]): break
        j += 1
    L = max((i for i, g in enumerate(good) if g), default=-1) + 2
    print(f"{k//sr//3600}:{k//sr%3600//60:02d}:{k/sr%60:04.1f}  first 20 s match {v:.2f}, goes on for about {L} s")
