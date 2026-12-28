"""Claim 2: is there an amplitude modulation at 61 Hz in DELOCK? Marks in CHECKS.txt.
Run from the project folder: OMP_NUM_THREADS=1 nice python3 -B analysis/skill-share/envelope.py > analysis/skill-share/envelope.txt
Needs numpy, scipy, ffmpeg and the videos in one-offs/ and "unfavorable semicircle"/."""
import csv, glob, subprocess
import numpy as np
from scipy.signal import butter, sosfiltfilt, hilbert
BANDS = ((300, 1000), (1000, 3000), (3000, 8000))
def sound(path, start=0, length=None):
    a = ["ffmpeg", "-nostdin", "-v", "error", "-ss", str(start)] + (["-t", str(length)] if length else []) + ["-i", path, "-vn", "-ac", "2", "-ar", "44100", "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(a, capture_output=True, stdin=subprocess.DEVNULL).stdout, np.float32).reshape(-1, 2); return x.astype(float), 44100
def envelope(x, fs, band):
    """Size of the analytic signal, brought to 1,050 values a second (averages of 42, after filtering)."""
    y = np.abs(hilbert(sosfiltfilt(butter(4, band, "bandpass", fs=fs, output="sos"), x))); n = len(y) // 42; return y[:n * 42].reshape(n, 42).mean(1), fs / 42
def spectrum(e, fs):
    w = np.hanning(len(e)); n = len(e) * 4; return np.fft.rfftfreq(n, 1 / fs), np.abs(np.fft.rfft((e - e.mean()) * w, n)) / w.sum()
def line(e, fs, lo=60.0, hi=62.0, a=50, b=72, gap=.5):
    f, s = spectrum(e, fs); m = (f >= lo) & (f <= hi); i = np.flatnonzero(m)[np.argmax(s[m])]; r = (f > a) & (f < b) & ((f < lo - gap) | (f > hi + gap))
    return f[i], s[i] / np.median(s[r]), 2 * s[i] / (e.mean() + 1e-12)
def windows(e, fs, lo=60.0, hi=62.0, a=50, b=72, sec=10):
    n = int(sec * fs); return np.array([line(e[i:i + n], fs, lo, hi, a, b) for i in range(0, len(e) - n + 1, n)])
def report(name, x, fs, lo=60.0, hi=62.0, a=50, b=72):
    for side, c in (("left", x[:, 0]), ("right", x[:, 1])):
        for band in BANDS:
            e, r = envelope(c, fs, band)
            if e.mean() < 1e-6: continue
            f, q, m = line(e, r, lo, hi, a, b); t = f"{name:34} {side:5} {band[0]:4}-{band[1]:4}  {f:7.3f} Hz  {q:6.1f} x middle  depth {100 * m:5.2f}%"
            if len(e) > 25 * r:
                W = windows(e, r, lo, hi, a, b); mode = max((np.sum(np.abs(W[:, 0] - g) <= .1), g) for g in W[:, 0]); t += f"  windows within 0.1 Hz of {mode[1]:.2f}: {mode[0]} of {len(W)}"
            print(t, flush=True)
        if np.allclose(x[:, 0], x[:, 1], atol=1e-4): break
def strongest(name, x, fs):
    c = x.mean(1); e, r = envelope(c, fs, (300, 3000)); f, s = spectrum(e, r); m = (f > 20) & (f < 200); g = np.flatnonzero(m); out = []
    for i in g[np.argsort(-s[g])]:
        if all(abs(f[i] - o[0]) > .5 for o in out): k = (np.abs(f - f[i]) < 10) & (np.abs(f - f[i]) > 1); out.append((f[i], s[i] / np.median(s[k]), 200 * s[i] / e.mean()))
        if len(out) == 6: break
    print(f"{name:34} strongest in the envelope, 20 to 200 Hz:", ", ".join(f"{a:.2f} Hz ({b:.0f} x, {d:.1f}%)" for a, b, d in out), flush=True)
def direct(name, x, fs):
    """A steady tone in the sound itself: 40 to 70 Hz."""
    c = x.mean(1); n = len(c); w = np.hanning(n); f = np.fft.rfftfreq(n, 1 / fs); s = np.abs(np.fft.rfft(c * w)); m = np.flatnonzero((f > 40) & (f < 70)); med = np.median(s[m]); top = []
    for i in m[np.argsort(-s[m])]:
        if all(abs(f[i] - q[0]) > .3 for q in top): top.append((f[i], s[i] / med))
        if len(top) == 5: break
    print(f"{name:34} tones in the sound itself, 40 to 70 Hz:", ", ".join(f"{a:.2f} ({b:.0f} x)" for a, b in top), "; at 59.9 to 60.1:", round(s[(f > 59.9) & (f < 60.1)].max() / med, 1), "; at 60.9 to 61.1:", round(s[(f > 60.9) & (f < 61.1)].max() / med, 1), flush=True)
if __name__ == "__main__":
    P = {n: glob.glob(g)[0] for n, g in (("DELOCK", "one-offs/first-channel/*DELOCK*"), ("UPRIGHT", "one-offs/second-channel/*UPRIGHT*"), ("REDLOC", "one-offs/second-channel/REDLOC*"), ("RELOCK", "one-offs/second-channel/RELOCK*"))}
    D, fs = sound(P["DELOCK"]); R, _ = sound(P["REDLOC"])
    print("DELOCK, 60 to 62 Hz"); report("DELOCK", D, fs)
    print("POSITIVE CONTROL"); report("RELOCK, seconds 60 to 240", *sound(P["RELOCK"], 60, 180))
    print("SENSITIVITY: DELOCK with an artificial modulation at 67 Hz, looked for at 66 to 68 Hz")
    t = np.arange(len(D))[:, None] / fs
    for m in (0, .01, .02, .05, .10): report(f"DELOCK, {100 * m:.0f}% at 67 Hz", D * (1 + m * np.sin(2 * np.pi * 67 * t)), fs, 66, 68, 56, 78)
    print("REDLOC at the same frequency, and at 60 to 62 divided by 1.524"); report("REDLOC", R, fs); report("REDLOC, 39.4 to 40.7 Hz", R, fs, 60 / 1.524, 62 / 1.524, 32, 48)
    print("UPRIGHT (12 seconds)"); report("UPRIGHT", *sound(P["UPRIGHT"]))
    print("STRONGEST LINES"); [strongest(n, x, fs) for n, x in (("DELOCK", D), ("REDLOC", R), ("UPRIGHT", sound(P["UPRIGHT"])[0]))]; [direct(n, x, fs) for n, x in (("DELOCK", D), ("REDLOC", R))]
    print("PARTS OF DELOCK, 30 seconds each"); [report(f"DELOCK from {s} s", D[s * fs:(s + 30) * fs], fs) for s in range(0, 170, 30) if (s + 20) * fs < len(D)]
    print("SEASON 20: 173 clips of 4 seconds, spectra of the envelope added up")
    C = [r for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["series"] == "unnamed" and r["season"] == "20"]
    for band in BANDS:
        tot, k = 0, 0
        for r in C:
            x, _ = sound(r["path"]); x = x[:int(3.8 * fs)]
            if len(x) < 3.8 * fs - 10: continue
            e, q = envelope(x.mean(1), fs, band); f, s = spectrum(e, q); tot = tot + (s / (e.mean() + 1e-9)) ** 2; k += 1
        m = (f >= 60) & (f <= 62); b = (f > 50) & (f < 72) & ~((f > 59.5) & (f < 62.5)); i = np.flatnonzero(m)[np.argmax(tot[m])]
        print(f"  {band}: {k} clips, highest at {f[i]:.2f} Hz, {(tot[i] / np.median(tot[b])) ** .5:.2f} x middle", flush=True)
    print("OTHER SOUNDTRACKS, seconds 30 to 203, for the background")
    for p in sorted(glob.glob("one-offs/*-channel/*"))[::9]:
        try: x, _ = sound(p, 30, 173)
        except Exception: continue
        if len(x) > 60 * fs: report(p.split("/")[-1].rsplit("-", 1)[0][:30], x[:, :1].repeat(2, 1), fs)
