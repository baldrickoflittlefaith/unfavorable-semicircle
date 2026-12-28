"""Made examples. python made.py SOUNDS WORK KIND(D|R) STRENGTH(1|2|3) NAME ... -> WORK/made/KIND-STRENGTH-NAME.{m4a,ogg}"""
import sys, os, subprocess, numpy as np, zlib
from scipy.io import wavfile
from scipy.signal import resample_poly, butter, sosfilt
SND, W, K, G = sys.argv[1:5]; R = 44100
for n in sys.argv[5:]:
    out = f"{W}/made/{K}-{G}-{n}." + ("m4a" if K == "D" else "ogg")
    if os.path.exists(out): continue
    g = np.random.default_rng(zlib.crc32(f"{K}{G}{n}".encode())); r, x = wavfile.read(f"{SND}/{n}.wav"); x = x.astype(np.float32); x = x if x.ndim == 1 else x.mean(1); x /= np.sqrt((x ** 2).mean())
    t = np.arange(len(x)) / R; sp = 1 + g.uniform(-.015, .015) + g.uniform(-.001, .001) * (t / t[-1] - .5) * 2 + g.uniform(.001, .002) * np.sin(2 * np.pi * 1.3 * t + g.uniform(0, 6)); x = np.interp(np.cumsum(sp), np.arange(len(x)), x).astype(np.float32)
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / R); X *= (np.maximum(f, 50) / 700) ** g.uniform(-.6, .6); x = np.fft.irfft(X, len(x)); x /= x.std(); x += sosfilt(butter(1, [300, 5000], "band", fs=R, output="sos"), g.normal(size=len(x))) * .15
    q, s = (g.uniform(-5.5, -3.5), g.uniform(.96, 1.04)) if K == "D" else (g.uniform(-14, -11.5), g.uniform(1.42, 1.62)); a, b = f"{W}/made/t1.wav", f"{W}/made/t2.wav"
    wavfile.write(a, R, (x / np.abs(x).max() * .9).astype(np.float32)); subprocess.run(["rubberband", "-q", "-t", f"{s:.5f}", "-p", f"{q:.4f}", a, b], check=True, stdin=subprocess.DEVNULL)
    y = wavfile.read(b)[1].astype(float); y = y / np.iinfo(np.int16).max if abs(y).max() > 2 else y; y /= y.std(); over, noise = {("D", "1"): (2, .5), ("D", "2"): (8, 1.4), ("R", "1"): (4, .7), ("R", "2"): (12, 1.8), ("D", "3"): (15, 3.), ("R", "3"): (20, 3.5)}[K, G]
    y = np.clip(y * over, -1, 1); u = np.fft.rfft(g.normal(size=len(y))); f = np.fft.rfftfreq(len(y), 1 / R); u *= 1 / np.sqrt(np.maximum(f, 60)); u = np.fft.irfft(u, len(y)); y = np.clip(y / y.std() + noise * u / u.std(), -3, 3); y = y * .3
    L = int((172.99 if K == "D" else 271.97) * R); o = int(g.uniform(1, 5) * R); y = y[o:o + L]; wavfile.write(a, R, y.astype(np.float32))
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", a] + (["-c:a", "aac", "-b:a", "96k"] if K == "D" else ["-c:a", "libvorbis", "-b:a", "86k"]) + [out], check=True, stdin=subprocess.DEVNULL)
    print(out.split("/")[-1], f"pitch {q:.2f}, length {s:.4f}, from {o/R:.2f} s, mean speed {sp.mean():.4f}, damage: overload x{over}, noise {noise}", flush=True)
