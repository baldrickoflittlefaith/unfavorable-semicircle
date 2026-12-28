"""A second way to the notes in RUN, written apart from notes.py: one long spectrum for each second, folded into one octave.
   nice python3 -B analysis/run-page/walk/second_check.py > analysis/run-page/walk/second_check.txt      (project folder; numpy, ffmpeg)"""
import subprocess, numpy as np
D = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/"
def fold(file, start, length, low=70, high=520):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(start), "-t", str(length), "-i", D + file, "-map", "0:a:0", "-ac", "1", "-ar", "8000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float)
    n = 16000; total = np.zeros(120); f = np.fft.rfftfreq(8 * n, 1 / 8000); use = (f > low) & (f < high); at = np.floor(120 * np.log2(f[use] / 440) + .5).astype(int) % 120
    for k in range(0, len(x) - n + 1, n // 2):              # two seconds, one second apart; each second counts the same
        s = np.abs(np.fft.rfft(x[k:k + n] * np.blackman(n), 8 * n))[use] ** 2; s = np.minimum(s / np.median(s), 200); total += np.bincount(at, s, 120) / np.bincount(at, minlength=120)
    return total / np.median(total)
for name, file, a, b in (("RUN 0:48 to 1:35", "♐RUN.mp4", 48, 47), ("RUN 0:10 to 0:28", "♐RUN.mp4", 10, 18), ("RUN 1:36 to 2:25", "♐RUN.mp4", 96, 49), ("NODE's melody", "♐NODE.mp4", 8219.37, 11.26)):
    t = fold(file, a, b); off = max(range(-5, 5), key=lambda o: np.sort(t[np.arange(12) * 10 + o])[-7:].sum()); v = t[(np.arange(12) * 10 + off) % 120]; order = np.argsort(v)[::-1]
    print(f"{name}: scale moved by {10 * off} hundredths; strength by note, 1 = middle of all pitches:", " ".join("%s %.1f" % ("A A# B C C# D D# E F F# G G#".split()[i], v[i]) for i in order))
