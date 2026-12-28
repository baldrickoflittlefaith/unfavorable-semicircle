"""fold.py FILE START SECONDS SIDE RATE OUT.png: step D. The wave from START, drawn in rows of 16 periods of 1/RATE, next to the mean absolute slope and mean absolute second difference at 48 places within a period (corners or steps at one place = values on a clock). Prints the same for RATE + 3.1 as luck."""
import sys, subprocess, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
f, t0, d, c, r, out = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels,sample_rate", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().split(","); sr = int(p[0]); nc = int(p[1])
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", t0, "-t", d, "-i", f, "-map", "0:a:0", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, nc).astype(float); a = a[:, c] if c < 2 else (a[:, 0]-a[:, 1])/2
def prof(r):
    ph = ((np.arange(1, len(a)-1)*r/sr) % 1*48).astype(int); s = np.abs(a[2:]-a[:-2])/2; q = np.abs(a[2:]-2*a[1:-1]+a[:-2]); n = np.bincount(ph, minlength=48).clip(1); return np.bincount(ph, s, 48)/n, np.bincount(ph, q, 48)/n
P, L = prof(r), prof(r+3.1); print(f.split("/")[-1], t0, "side", c, "rate", r, "| slope: highest over middle %.2f (luck %.2f) | corners %.2f (luck %.2f)" % (P[0].max()/np.median(P[0]), L[0].max()/np.median(L[0]), P[1].max()/np.median(P[1]), L[1].max()/np.median(L[1])), "| level sd %.4f" % a.std())
fig, ax = plt.subplots(3, 1, figsize=(13, 12)); s = int(np.argmax(np.convolve(a*a, np.ones(2000), "same"))); s = max(0, s-300); m = int(24*sr/r); ax[0].plot(np.arange(m)*r/sr+(s*r/sr) % 1, a[s:s+m], ".-", lw=.8, ms=3); ax[0].set_xticks(range(0, 25)); ax[0].grid(alpha=.3)
ax[1].plot(P[0]/np.median(P[0])); ax[1].plot(P[1]/np.median(P[1])); ax[1].plot(L[1]/np.median(L[1]), ":")
k = np.arange(300)[:, None]*16+np.arange(16*24)/24; j = s+k*sr/r; j = j[j[:, -1] < len(a)-1]; ax[2].imshow(np.interp(j.ravel(), np.arange(len(a)), a).reshape(j.shape), aspect="auto", cmap="gray", interpolation="nearest"); plt.tight_layout(); plt.savefig(out, dpi=55)
