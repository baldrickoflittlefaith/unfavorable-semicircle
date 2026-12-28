"""T4 and T6, for the eye: spectrograms of REDLOC's last 25 s and of STRAND 0 and 1, 0:44 to 1:04; loudness and pitch by second. nice PYTHON -B analysis/reddit-reading/pictures.py > analysis/reddit-reading/pictures.txt"""
import subprocess, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
def rd(f, side=0, sr=8000): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout, np.float32).reshape(-1, 2)[:, side].astype(float)
Y = "sources/web-finds/youtube-reuploads/"; F = [("REDLOC", "one-offs/second-channel/REDLOC-xYmtkMeqjxk.webm", 0, 246, 272), *[(f"STRAND {k}, {w}", Y + n, s, 40, 60) for k, n in ((0, "Zi-uLgHqHm0.mp4"), (1, "_rWvYAIGyHo.mp4")) for s, w in ((0, "left"), (1, "right"))]]
fig, ax = plt.subplots(5, 1, figsize=(15, 17))
for p, (n, f, side, a, b) in zip(ax, F):
    x = rd(f, side); print(n, len(x) / 8000, "s"); y = x[a * 8000:b * 8000]; p.specgram(y, NFFT=512, noverlap=384, Fs=8000, xextent=(a, b), cmap="magma", vmin=-110); p.set_title(n + ", seconds"); p.set_ylim(0, 4000)
    rows = []
    for s in range(int(len(x) / 8000)):
        w = x[s * 8000:(s + 1) * 8000]; g = []; q = 0
        for k in range(0, 7200, 400):
            u = w[k:k + 800]; u = u - u.mean()
            if u.std() < 1e-5: continue
            c = np.correlate(u, u, "full")[799:]; c = c / c[0]; j = 27 + int(c[27:115].argmax()); g.append(8000 / j if c[j] > .6 else np.nan)
        g = np.array(g or [np.nan]); rows.append((s, 20 * np.log10(w.std() + 1e-9), np.isfinite(g).mean(), np.nanmedian(g) if np.isfinite(g).any() else 0, np.nanstd(g) if np.isfinite(g).sum() > 2 else 0))
    R = np.array(rows); print("  all seconds: loudness 10%, middle, 90%:", np.percentile(R[:, 1], (10, 50, 90)).round(1), "; share with a pitch of 70 to 300 Hz:", np.percentile(R[:, 2], (10, 50, 90)).round(2))
    for r in rows:
        if a + 4 <= r[0] < b - 2: print("  %d:%02d loudness %.1f dB, share pitched %.2f, pitch %.0f Hz, spread %.0f" % (r[0] // 60, r[0] % 60, *r[1:]))
plt.tight_layout(); plt.savefig("analysis/reddit-reading/pictures.png", dpi=75)
