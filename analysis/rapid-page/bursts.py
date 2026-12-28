"""How regular are the bursts in RAPID's sound? Loudness curves in four bands of pitch, 1.2 to 50.8 s, compared with themselves later (1 the same, 0 unrelated).
Control: the same curves cut into 0.25 s pieces and shuffled, 500 times. Run from the project folder: nice python3 -I analysis/rapid-page/bursts.py > analysis/rapid-page/bursts.txt"""
import glob, subprocess, numpy as np
f = glob.glob("one-offs/second-channel/*RAPID*.webm")[0]; R = 11025; H = 110
a = np.frombuffer(subprocess.run(["nice", "ffmpeg", "-v", "error", "-threads", "1", "-t", "50.8", "-i", f, "-f", "f32le", "-ac", "1", "-ar", str(R), "-"], capture_output=True).stdout, np.float32)[int(1.2 * R):]
W = 512; F = np.abs(np.fft.rfft(np.stack([a[i:i + W] * np.hanning(W) for i in range(0, len(a) - W, H)]), axis=1)) ** 2; hz = np.fft.rfftfreq(W, 1 / R); rng = np.random.default_rng(1); dt = H / R
def curve(lo, hi):
    e = np.log(F[:, (hz >= lo) & (hz < hi)].sum(1) + 1e-9); k = np.ones(5) / 5; e = np.convolve(e, k, "same"); t = np.arange(len(e)); return e - np.polyval(np.polyfit(t, e, 3), t)
def ac(e, L): return np.array([np.corrcoef(e[:-l], e[l:])[0, 1] for l in L])
L = np.arange(int(.35 / dt), int(2.6 / dt))
for lo, hi in ((60, 300), (300, 1000), (1000, 2500), (2500, 5000)):
    e = curve(lo, hi); s = ac(e, L); n = int(.25 / dt); q = e[:len(e) // n * n].reshape(-1, n); ctl = [ac(q[rng.permutation(len(q))].ravel(), L[::2]).max() for _ in range(500)]
    pk = [i for i in range(1, len(s) - 1) if s[i] > s[i - 1] and s[i] >= s[i + 1]]; pk = sorted(pk, key=lambda i: -s[i])[:5]
    print(f"{lo} to {hi} Hz: best delays", ", ".join(f"{L[i] * dt:.2f} s ({s[i]:.2f})" for i in pk), f"| shuffled: middle {np.median(ctl):.2f}, 99 of 100 below {np.percentile(ctl, 99):.2f}")
    g = np.convolve(e, np.ones(15) / 15, "same"); m = [i for i in range(12, len(g) - 12) if g[i] == g[i - 12:i + 13].max() and g[i] > g.std() * .5]; d = np.diff(m) * dt; print(f"   peaks of the smoothed curve: {len(m)}; gaps 25, 50, 75%: {np.percentile(d, [25, 50, 75]).round(2).tolist()}")
