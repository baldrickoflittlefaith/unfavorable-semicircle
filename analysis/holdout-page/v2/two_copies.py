"""HOLDOUT and RESET STRANGE YD compared at seven places, 20 seconds each. Run from the project folder: python3 -B analysis/holdout-page/v2/two_copies.py
Both sounds are decoded at 48,000 samples a second from the first sample of the file. A first version let ffmpeg jump to the place (-ss before -i);
in the WebM file such a jump lands up to 20 ms beside it, which made the delay 69.6 ms. The delay is searched over +-0.2 s; the level is the best single factor."""
import subprocess, numpy as np
A, B, R = "one-offs/second-channel/HOLDOUT.webm", "one-offs/second-channel/RESET_STRANGE_YD-234123114.mp4", 48000
T, M = (10, 900, 1800, 2700, 3600, 4500, 5450), 20 * R // 100
def cuts(f):
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-vn", "-ar", str(R), "-f", "f32le", "-"], stdout=subprocess.PIPE); at, out = 0, []
    for t in T:
        first, last = int((t - .2) * R), int((t + 20.2) * R)
        while at < first: n = min(first - at, R); p.stdout.read(4 * n); at += n
        out.append(np.frombuffer(p.stdout.read(4 * (last - first)), "<f4").astype(float)); at = last
    p.kill(); return out
W = int(.2 * R)
for t, a, b in zip(T, cuts(A), cuts(B)):
    a = a[W:W + 20 * R]; a = a - a.mean(); n = 2 ** 21; c = np.fft.irfft(np.fft.rfft(b, n) * np.fft.rfft(a, n).conj(), n)[:len(b) - len(a) + 1]; k = int(c.argmax())
    s = b[k:k + len(a)]; s = s - s.mean(); like = a @ s / np.sqrt((a @ a) * (s @ s)); g = a @ s / (s @ s)
    print(f"{t // 3600}:{t // 60 % 60:02d}:{t % 60:02d}  RESET STRANGE YD later by {(k - W) / R * 1000:.2f} ms, likeness {like:.4f}, HOLDOUT {np.sqrt(a @ a / (s @ s)):.3f} times as loud, left over {np.std(a - g * s) / np.std(a):.3f} of the wave")
