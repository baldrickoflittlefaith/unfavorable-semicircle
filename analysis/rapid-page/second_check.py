"""The three new figures on RAPID's page by other routes, sharing no code with measure.py, first_frame.py and bursts.py.
Run from the project folder: nice python3 -I analysis/rapid-page/second_check.py > analysis/rapid-page/second_check.txt"""
import glob, subprocess, wave, io, numpy as np
f = glob.glob("one-offs/second-channel/*RAPID*.webm")[0]; run = lambda *a: subprocess.run(["nice", *a], capture_output=True).stdout
h = [l.split(",")[-1].strip() for l in run("ffmpeg", "-v", "error", "-threads", "2", "-i", f, "-map", "0:v:0", "-fps_mode", "passthrough", "-f", "framemd5", "-").decode().splitlines() if l[0] != "#"]
k = [i for i in range(len(h) - 1) if h[i] == h[i + 1]]
print(f"1. Checksums of {len(h)} frames in full colour. Equal neighbours: {len(k)}; frame 0 the same as frame 1: {h[0] == h[1]}; pairs before frame 4,000: {[i for i in k if i < 4000]}")
b = np.frombuffer(open("viewer/composites/one-offs/rapid.rgb", "rb").read(), np.uint8)[1::3].astype(float); b -= b.mean()
P = np.fft.irfft(np.abs(np.fft.rfft(b, 1 << 19)) ** 2, 1 << 19)
print("2. The whole list of frames against itself, nothing masked: the best distance near K rows of 499, and the lean of the background per row of 500 that it means")
for K in (1, 2, 5, 10, 20, 40, 43, 60, 80, 85, 100, 120):
    w = np.arange(K * 499 - 6, K * 499 + 7); i = w[np.argmax(P[w])]; print(f"   {K} rows: {i} = {K} x 499 {i - K * 499:+d}, lean {i / K - 500:.4f}")
w = wave.open(io.BytesIO(run("ffmpeg", "-v", "error", "-threads", "1", "-ss", "1.2", "-t", "49.6", "-i", f, "-af", "highpass=f=2500,lowpass=f=5000", "-ar", "16000", "-f", "wav", "-"))); s = np.frombuffer(w.readframes(10 ** 7), np.int16).astype(float)
def beat(x):
    e = np.abs(x[:len(x) // 160 * 160]).reshape(-1, 160).mean(1); e = (e - e.mean()) * np.hanning(len(e)); p = np.abs(np.fft.rfft(e, 1 << 16)) ** 2; q = np.fft.rfftfreq(1 << 16, .01); u = (q > .5) & (q < 3); return 1 / q[u][np.argmax(p[u])], p[u].max() / np.median(p[u])
print("3. Loudness between 2,500 and 5,000 Hz, strongest beat between 0.33 and 2 s:", ", ".join(f"{n} {t:.3f} s ({r:.0f} times the middle)" for n, (t, r) in (("whole", beat(s)), ("first half", beat(s[:len(s) // 2])), ("second half", beat(s[len(s) // 2:])))))
