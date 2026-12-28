"""sound_checks.py: where the text is, how loud, how steady and in what frequencies.   nice python3 -B analysis/poem-page/sound_checks.py > analysis/poem-page/sound_checks.txt
Decodes every FEND and FOND soundtrack and MAX TEND at 44,100 samples a second. Run from the project folder. numpy, ffmpeg and ffprobe only."""
import glob, hashlib, subprocess, numpy as np
A = "archive-org/unfavorablesemicircle_201912/youtube2/"; M = glob.glob("one-offs/second-channel/*MAX_TEND*")[0]; SR = 44100; out = lambda *a: subprocess.run(a, stdout=subprocess.PIPE, check=True).stdout
def channels(f): return int(out("ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of", "csv=p=0", f).split(b",")[0])
def wave(f): c = channels(f); return np.frombuffer(out("ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-f", "f32le", "-"), "<f4").reshape(-1, c)
group = {}; keep = {}
for f in sorted(glob.glob(A + "FEND *")) + sorted(glob.glob(A + "FOND *")) + [M]:
    x = wave(f); name = f.split("/")[-1].split("-")[0]; group.setdefault((x.shape[1], len(x), hashlib.md5(x.tobytes()).hexdigest()[:8]), []).append(name)
    if name in ("FEND 2", "FEND 12", "FOND 0") or f == M: keep["MAX TEND" if f == M else name] = (f, x[:, -1].astype(float), x[:, 0].astype(float))
print("identical decoded sound, bit for bit:"); [print("  %d channel(s), %.3f s, %s: %s" % (c, n / SR, h, ", ".join(v))) for (c, n, h), v in group.items()]
for n, (f, y, other) in keep.items():
    s = np.array([np.median(np.abs(y[i:i + SR // 10])) > .05 for i in range(0, len(y), SR // 10)]); e = np.flatnonzero(np.diff(np.r_[0, s, 0])); print("%s: off-centre sound (0.1 s steps) from-to:" % n, [(round(a / 10, 1), round(b / 10, 1)) for a, b in zip(e[::2], e[1::2]) if b - a > 5])
SPAN = {"FEND 2": (0, 87.29), "FEND 12": (0, 1217.85), "FOND 0": (87.32, 1305.15), "MAX TEND": (87.36, 1305.19)}
for n, (a, b) in SPAN.items():
    f, y, other = keep[n]; z = y[int(a * SR):int(b * SR)]; m = np.array([np.median(z[i:i + 2 * SR]) for i in range(0, len(z) - 2 * SR, 2 * SR)]); p = [l.split(",") for l in out("ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "packet=pts_time,size", "-of", "csv=p=0", f).decode().split()]
    print("%s, page %.2f to %.2f s: mean %.4f, rest level %.4f (sd over 2 s pieces %.5f = %.3f of a byte), swing about the mean %.4f = %.1f dB, coded at %.1f kbit/s" % (n, a, b, z.mean(), np.median(z), m.std(), m.std() * 128, z.std(), 20 * np.log10(z.std()), sum(int(q[1]) for q in p if a <= float(q[0]) < b) * 8 / (b - a) / 1000))
z = keep["FOND 0"][2]; print("FOND 0 left channel: swing %.4f = %.1f dB" % (z.std(), 20 * np.log10(z.std())))
y = keep["MAX TEND"][1]; smooth = lambda q: q - np.convolve(q, np.ones(441) / 441, "same"); print("MAX TEND above about 50 Hz: 3 to 21 s (the voice) %.4f, 30 to 80 s %.4f" % (smooth(y[3 * SR:21 * SR]).std(), smooth(y[30 * SR:80 * SR]).std()))
z = keep["FEND 12"][1][600 * SR:600 * SR + 2 ** 21]; F = np.abs(np.fft.rfft((z - z.mean()) * np.hanning(len(z)))) ** 2; h = np.fft.rfftfreq(len(z), 1 / SR); ref = F[(h >= 1) & (h < 10)].mean()
print("FEND 12, strength by frequency, dB against 1 to 10 Hz:", ", ".join("%d-%d Hz %.0f" % (a, b, 10 * np.log10(F[(h >= a) & (h < b)].mean() / ref)) for a, b in ((10, 20), (20, 30), (30, 40), (40, 46), (46, 47), (47, 48), (48, 49), (49, 50), (50, 60), (100, 200), (1000, 2000)))); print("share of the energy below 48 Hz: %.4f%%" % (100 * F[h < 48].sum() / F.sum()))
def peak(y, a, b): i = a + int(y[a:b].argmax()); p = np.polyfit(np.arange(-60, 61), y[i - 60:i + 61], 2); return i - p[1] / 2 / p[0]
for n, t in (("FEND 2", 2.35), ("FOND 0", 2.35), ("MAX TEND", 2.385), ("FOND 0", 1314.815), ("MAX TEND", 1314.824), ("FOND 0", 1473.629), ("MAX TEND", 1473.638)):
    y = keep[n][1]; P = np.array([peak(y, int(t * SR) + k * 236 * 441 - 300, int(t * SR) + k * 236 * 441 + 300) for k in range(25)]); K = np.arange(25); u = slice(9, 25) if t < 3 else slice(0, 25); a, b = np.polyfit(K[u], P[u], 1); f = int(b - 236 * 441)
    print("%s, alphabet with b at %.4f s: %.4f samples a character; a belongs at %.4f s, where the level is %s, and one character later %s" % (n, b / SR, a / 236, f / SR, "%.0f" % (y[f] * 128 + 128) if f >= 0 else "before the start", "%.0f" % (y[f + 441] * 128 + 128) if f >= 0 else "-"))
for n, t in (("FEND 12", 2.34), ("FOND 0", 89.65), ("MAX TEND", 89.685)): b = peak(keep[n][1], int(t * SR) - 300, int(t * SR) + 300) / 441; print("%s, the poem's B at character %.2f of the sound; the last alphabet before it, counted from its a, ends at %s" % (n, b, {"FEND 12": "-", "FOND 0": "%.2f" % (-1.0 + 8730), "MAX TEND": "%.2f" % (2.51 + 8730)}[n]))
