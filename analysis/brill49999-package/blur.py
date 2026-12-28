"""Does compression of the clip alone explain why its heights fit BRILL 49999 better than bytes calculated from them (19 of 22 pieces, 1.2 times)?   Written after file_or_clip.py and zeros.py.
Ours, labelled: the bytes read from the clip are taken as a true file. They are written as A-law heights at 44,100 a second and compressed as the clip is (AAC, one channel), at several strengths. From that, bytes are calculated again. A sound like BRILL's is made (a) from the true bytes, (b) from the compressed heights.
If (a) also gives heights an advantage of about 1.2, the first test says nothing against the file."""
import numpy as np, contextlib, io, subprocess, tempfile, os
with contextlib.redirect_stdout(io.StringIO()): exec(open("analysis/brill49999-package/lead_check.py").read())
x = dec(clip, 0); b = to_bytes(x); h = V[b.astype(int)]
def low(v): S = np.fft.rfft(v - v.mean()); q = np.fft.rfftfreq(len(v), 1 / 2400); S[(q > 1050) | (q < 20)] = 0; return np.fft.irfft(S, len(v))
c = lambda a, b: float(np.corrcoef(np.diff(a), np.diff(b))[0, 1])
def lag(a, b): n = len(a); s = np.fft.irfft(np.fft.rfft(b - b.mean(), 2 * n) * np.conj(np.fft.rfft(a - a.mean(), 2 * n))); k = int(np.argmax(s)); return k if k < n else k - 2 * n
print(f"measured in BRILL 49999: heights / bytes = {0.202 / 0.171:.2f}")
for rate in ("48k", "64k", "96k", "128k", "192k"):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "-", "-c:a", "aac", "-b:a", rate, d + "/a.mp4"], input=(h * .95).astype("<f4").tobytes(), check=True); y = dec(d + "/a.mp4", 0) / .95
    k = lag(h, y); y = y[max(0, k):][:len(h)]; n = min(len(y), len(h)); y = y[:n]; b2 = to_bytes(y); file, slowed = low(b[:n]), low(y)
    print(f"ours, {rate}: heights kept at {c(h[:n], y):.2f} | sound made from the file: heights {c(file, y):.3f}, bytes {c(file, b2):.3f}, ratio {c(file, y) / c(file, b2):.2f} | sound made from the clip: heights {c(slowed, y):.3f}, bytes {c(slowed, b2):.3f}, ratio {c(slowed, y) / c(slowed, b2):.2f}")
