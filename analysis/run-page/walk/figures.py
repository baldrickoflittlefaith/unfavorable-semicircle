"""The drawings and sounds of RUN's page.   OMP_NUM_THREADS=1 nice PYTHON -B analysis/run-page/walk/figures.py [EMPTYFOLDER]     (project folder; numpy, scipy, matplotlib, PIL, ffmpeg). With a folder for temporary files, the rounding steps are drawn too."""
import sys, subprocess
import numpy as np
from PIL import Image
sys.path[:0] = ["analysis/shorter-pages", "analysis/run-page/walk"]
import kit; from kit import *; kit.O = "analysis/run-page/walk/"
from song import snd, T, R
PIC = np.asarray(Image.open("analysis/widths-and-delock/pictures/run-449.png").convert("RGB")); text = "Did you hear my song"
# 1. the marks, five letters to a line
q = 21; H = 158; im, d = sheet(4 * H + 8)
for line in range(4):
    a = 45 * line; y = H * line + 62; put(im, PIC[:1, a:a + 45], 26, y, 45 * q, 62)
    for k in range(5):
        x = 26 + 9 * k * q; ch = text[5 * line + k]; words(d, x + 4 * q, y - 14, ch if ch != " " else "space", INK if ch != " " else DIM, 46 if ch != " " else 34, "ms"); d.line([x + 3, y + 72, x + 8 * q - 3, y + 72], fill=ORANGE, width=4)
save(im, "message.png")
# 2. the held notes, 0:48 to 1:35: strength by pitch and time
x = snd(T + "♐RUN.mp4", 47, 50); W = 12000; hop = 800; P = np.array([np.abs(np.fft.rfft(x[k:k + W] * np.hanning(W), 4 * W)) for k in range(0, len(x) - W, hop)]).T; F = np.fft.rfftfreq(4 * W, 1 / R)
m = np.arange(77.5, 50, -.05); edge = lambda v: np.searchsorted(F, 440 * 2 ** ((v - 69) / 12)); A = 20 * np.log10(np.array([P[edge(v - .1):edge(v + .1) + 1].max(0) for v in m]) + 1e-6); t0 = 47 + W / 2 / R; t = t0 + np.arange(A.shape[1]) * hop / R; ok = (t >= 48) & (t <= 95); A = A[:, ok]
A = A - np.percentile(A, 55); v = (A / np.percentile(A, 99.7)).clip(0, 1)[..., None]; c = (np.array([12, 12, 12]) + v * (np.array([255, 190, 110]) - 12)); im, d = sheet(900); put(im, c, 134, 20, 846, 800, True)
for n, s in ((51, "D#"), (53, "F"), (54, "F#"), (56, "G#"), (58, "A#"), (60, "C"), (61, "C#"), (63, "D#"), (65, "F"), (66, "F#"), (68, "G#"), (70, "A#"), (72, "C"), (73, "C#"), (75, "D#"), (77, "F")):
    y = 20 + 800 * (77.5 - n) / 27.5; X = 118 if s in ("C", "D#", "F", "G#", "A#") else 56; d.line([X + 6, y, 128, y], fill=DIM, width=2); d.text((X, y), s, font=font(34), fill=INK, anchor="rm")
for s in range(50, 95, 10): X = 134 + 846 * (s - 48) / 47; d.line([X, 820, X, 832], fill=DIM, width=3); d.text((X, 838), "%d:%02d" % (s // 60, s % 60), font=font(36), fill=INK, anchor="mt")
save(im, "chords.png")
# 3. sounds, made quieter: a stretch with the held notes, and the held notes alone, made by this project
def mp3(y, name, rate=44100, dB=-23):
    y = y / np.sqrt((y ** 2).mean()) * 10 ** (dB / 20); n = rate // 20; y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n); y = y.clip(-.9, .9)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(rate), "-ac", "1", "-i", "-", "-b:a", "96k", "-map_metadata", "-1", kit.O + name], input=y.astype(np.float32).tobytes(), check=True); print(name, round(len(y) / rate, 1), "s, highest", round(float(np.abs(y).max()), 2))
snd44 = lambda s, n: np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(s), "-t", str(n), "-i", T + "♐RUN.mp4", "-map", "0:a:0", "-ac", "1", "-ar", "44100", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float)
mp3(snd44(48, 20), "chords.mp3")
W = int(1.5 * R); HOP = .25; f4 = np.fft.rfftfreq(4 * W, 1 / R); x = snd(T + "♐RUN.mp4", 48, 48.5); P = np.array([np.abs(np.fft.rfft(x[k:k + W] * np.hanning(W), 4 * W)) ** 2 for k in range(0, len(x) - W, int(HOP * R))])
def band(m, w): a, b = np.searchsorted(f4, [440 * 2 ** ((m - 69 - w) / 12), 440 * 2 ** ((m - 69 + w) / 12)]); return P[:, a:max(b, a + 1)].max(1)
out = np.zeros(48 * 44100)
for m in range(36, 72):                                    # the same rule as in notes.py
    s = 10 * np.log10(band(m, .3) / (.5 * (band(m - .5, .15) + band(m + .5, .15)))); on = np.r_[0, (s >= 6).astype(int), 0]
    for i, j in zip(np.flatnonzero(np.diff(on) == 1), np.flatnonzero(np.diff(on) == -1)):
        if (j - i) * HOP < 2: continue
        n = int((j - i) * HOP * 44100); z = np.arange(n) / 44100; w = np.minimum(1, np.minimum(z, z[::-1]) / .15); a = int((i * HOP + .75) * 44100); y = sum(np.sin(2 * np.pi * h * 440 * 2 ** ((m - 69) / 12) * z) / h ** 1.5 for h in (1, 2, 3)) * w; out[a:a + n] += y[:len(out) - a]
mp3(out[int(.7 * 44100):], "notes-ours.mp3", dB=-22)
# 4. the rounding steps, from analysis/reuse-source/figure.py, in this wiki's colours
if len(sys.argv) > 1:
    g = {"__name__": "x"}; E = "archive-org/unfavorablesemicircle_201912/youtube2/"; import glob; W0 = sys.argv[1]
    for f, o in ((glob.glob("one-offs/second-channel/*HARVEST*")[0], "harv"), (glob.glob(E + "*DUAL 5-*.mp4")[0], "dual")): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f, "-t", "3", "-vn", "-ar", "44100", "-c:a", "pcm_f32le", f"{W0}/{o}.wav"], check=True)
    exec(open("analysis/reuse-source/hs_step.py").read().split("if __name__")[0], g); im, d = sheet(860)
    for n, (k, nm, col) in enumerate((("CAB", "CAB, accepted", DIM), ("DUAL", "DUAL, accepted", DIM), ("RUN", "RUN", ORANGE), ("ZUFCHO 16-bit > 48k > 96k", "Copy by this project", BLUE))):
        xx, u0, v0 = g["X"][k]; Q = []
        for u, v in ((0, .5), (.5, 1)):
            if u < u0 or v > v0: continue
            y = g["lineup"](xx, int(u * g["R"]), int(v * g["R"]) - 1)[0]; I = [j for j, (i, s) in enumerate(g["B"]) if s + 300 > g["H0"] + u * g["R"] and s + 2 * g["M"] - 300 < g["H0"] + v * g["R"]]; r = (g["lines"](y, g["B"]) / g["st"])[I][g["k0"][I] != 0]; Q.append(r - np.round(r))
        Q = np.concatenate(Q); h = 100 * np.histogram(Q, np.linspace(-.5, .5, 21))[0] / len(Q); X0 = 20 + 500 * (n % 2); Y0 = 370 + 420 * (n // 2); print(k, h.round(1).tolist()); d.text((X0 + 230, Y0 - 340), nm, font=font(38), fill=INK, anchor="mm")
        for b, z in enumerate(h): d.rectangle([X0 + 23 * b, Y0 - 32 * z, X0 + 23 * b + 18, Y0], fill=col)
        for e in range(X0, X0 + 460, 16): d.line([e, Y0 - 160, e + 8, Y0 - 160], fill=INK, width=3)
        for xx_, w_, an in ((X0, "between", "lt"), (X0 + 230, "on a step", "mt"), (X0 + 460, "between", "rt")): d.text((xx_, Y0 + 8), w_, font=font(34), fill=DIM, anchor=an)
    save(im, "steps.png")
