"""When the regular 61 a second is present in RELOCK's sound, in steps of 10 s, both sides; the upper edge; the likeness of the sides.
Run from the project folder: python -B analysis/relock-page/lines.py"""
import subprocess, glob, numpy as np
f = glob.glob("one-offs/second-channel/RELOCK*.webm")[0]; sr = 8000; n = 10 * sr
raw = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "1", "-i", f, "-map", "0:a:0", "-ar", str(sr), "-f", "f32le", "-"], stdout=subprocess.PIPE)
fr = np.fft.rfftfreq(n, 1 / sr); w = np.hanning(n)[:, None]; out = []; tot = 0; t = 0
def ratio(P, h):   # power at the line against the middle value of the 12 Hz around it, in dB
    m = abs(fr - h) < .15; o = (abs(fr - h) > 1) & (abs(fr - h) < 6); return 10 * np.log10(P[m].max() / np.median(P[o]))
while len(c := raw.stdout.read(n * 8)) == n * 8:
    x = np.frombuffer(c, "<f4").reshape(-1, 2); P = (abs(np.fft.rfft(x * w, axis=0)) ** 2); tot = tot + P.sum(1); out.append((t, min(np.median([ratio(P[:, s], 61 * k) for k in (1, 2, 3, 4)]) for s in (0, 1)), np.corrcoef(x.T)[0, 1], x.std())); t += 10
o = np.array(out); on = o[:, 1] >= 20
print("strength of the lines at 61, 122, 183 and 244 (dB over surroundings, weaker side), every 10 s:", o[:, 1].round().astype(int).tolist())
print("stretches at 20 dB or more:"); e = np.flatnonzero(np.diff(np.r_[0, on.astype(int), 0]))
print("  " + "; ".join(f"{int(a) * 10}-{int(b) * 10} s" for a, b in zip(e[::2], e[1::2])), "; together", int(on.sum() * 10), "s of", len(o) * 10)
print("likeness of the sides in 10 s:", "lowest", o[:, 2].min().round(2), "highest", o[:, 2].max().round(2))
print("mean power by band, dB against 100 to 1000 Hz:", {f"{a}-{b}": round(float(10 * np.log10(tot[(fr >= a) & (fr < b)].mean() / tot[(fr >= 100) & (fr < 1000)].mean())), 1) for a, b in ((20, 100), (100, 1000), (1000, 1200), (1200, 1300), (1300, 1400), (1400, 1500), (1500, 2000), (2000, 3000), (3000, 3900))})
