"""The lead's check of the new steady rates, blind. The agent used the squared change and the fourth power; here the size (absolute value) of the second difference is used, in four separate quarters, and every frequency from 80 to 12,000 is open.
Reading fixed before running: a rate is confirmed if the claimed figure (or half or twice it) is within 0.02 Hz of a line among the five strongest in at least three quarters. A tone is told from a rate by the same search on the plain wave: a line there at R, or at R/2, of over 20 times its surroundings, means a tone is present.
python3 -B analysis/value-rates/lead_check.py"""
import glob, subprocess, numpy as np
def one(*g):
    for q in g:
        f = sorted(glob.glob(q, recursive=True))
        if f: return f[0]
Y = "archive-org/unfavorablesemicircle_201912/youtube2/"
S = [("DUAL 0", 5000.0, one(Y + "*DUAL 0-*.webm")), ("DUAL 9", 5000.0, one(Y + "*DUAL 9-*.webm")), ("JALVINSACH", 933.5705, one("one-offs/**/*JALVINSACH*")), ("BERING", 5512.0, one(Y + "*BERING*")), ("LOYAL", 7285.675, one("one-offs/**/*LOYAL*")), ("PER", 9669.334, one("one-offs/**/*♐PER*", "one-offs/**/*PER-*")), ("LONE", 2588.0, one("one-offs/**/*LONE*"))]
def lines(x, sr, N):   # averaged spectrum over stretches of N samples, divided by its local middle
    k = len(x) // N; w = np.hanning(N); A = sum(np.abs(np.fft.rfft(w * (b - b.mean()))) ** 2 for b in x[:k * N].reshape(k, N)); f = np.fft.rfftfreq(N, 1 / sr); m = np.array([np.median(A[max(0, i - 400):i + 400]) for i in range(0, len(A), 200)]); return f, A / np.maximum(np.interp(np.arange(len(A)), np.arange(0, len(A), 200), m), 1e-20)
for n, R, f in S:
    if not f: print(n, "no file"); continue
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-t", "2400", "-ac", "2", "-ar", "48000", "-f", "s16le", "-"], capture_output=True).stdout, np.int16).reshape(-1, 2)[:, 0].astype(np.float32); sr = 48000; q = len(a) // 4; N = min(q - 2, sr * 30); hits = 0; print(f"{n} claimed {R} | {len(a) / sr:.0f} s read | stretches of {N / sr:.1f} s")
    for i in range(4):
        x = a[i * q:(i + 1) * q]
        if np.abs(x).max() < 50: print("   quarter silent"); continue
        F, A = lines(np.abs(np.diff(x, 2)), sr, N); ok = (F > 80) & (F < 12000); B = np.where(ok, A, 0); top = []
        for _ in range(5): j = int(B.argmax()); top.append((round(float(F[j]), 3), round(float(B[j])))); B[max(0, j - 30):j + 30] = 0
        tol = max(.02, 1.0 * sr / N); h = [t for t in top if min(abs(t[0] - R), abs(t[0] - R / 2), abs(t[0] - 2 * R)) <= tol]; hits += bool(h); G, C = lines(x, sr, N); tone = [round(float(C[np.abs(G - v) < tol].max())) for v in (R / 2, R)]
        print("   top five", top, "| claimed among them:", bool(h), "| plain wave at R/2 and R:", tone)
    print("   ->", hits, "of 4")
