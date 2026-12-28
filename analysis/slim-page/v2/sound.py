"""The sound figures of the page SLIM, measured again (25 December 2026).   nice PYTHON -B analysis/slim-page/v2/sound.py > analysis/slim-page/v2/sound.txt      (project folder; numpy, scipy, ffmpeg)"""
import glob, subprocess, numpy as np
from scipy.signal import fftconvolve
def snd(f, t=0, n=None):
    a = ["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t)] + (["-t", str(n)] if n else []) + ["-i", f, "-map", "0:a:0", "-ac", "2", "-ar", "11025", "-f", "f32le", "-"]; x = np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, "<f4"); return x.reshape(-1, 2).astype(float)
R = 11025; W = [glob.glob(f"archive-org/unfavorablesemicircle_201912/youtube2/*SLIM {i}-*.webm")[0] for i in range(4)]; S = [snd(f) for f in W]; H0 = 24180; H = snd("one-offs/second-channel/♐HARVEST-Zi0Xvn2AeFc.webm", H0, 420)[:, 0]
print("equal sample by sample: SLIM 0 and 2", np.array_equal(S[0], S[2]), "| SLIM 1 and 3", np.array_equal(S[1], S[3]), "| SLIM 0 and 1", np.array_equal(S[0], S[1]))
def ncc(big, small):
    s = small - small.mean(); n = len(s); num = fftconvolve(big, s[::-1], "valid"); c = np.cumsum(np.r_[0, big]); c2 = np.cumsum(np.r_[0, big ** 2]); m = (c[n:] - c[:-n]) / n; v = (c2[n:] - c2[:-n]) / n - m ** 2; return num / np.sqrt(np.maximum(v * n, 1e-12) * (s ** 2).sum())
for i in (1, 3, 0):
    x = S[i][:, 0]; z = ncc(H, x[470 * R:490 * R]); k = int(z.argmax()); far = np.abs(np.arange(len(z)) - k) > R // 20; print(f"SLIM {i} left, 7:50 to 8:10: best place in 7 minutes of HARVEST (one channel) {H0 + k / R:.3f} s, likeness {z[k]:.4f}, best elsewhere {z[far].max():.3f}")
    if z[k] < .9: continue
    d = k - 470 * R; b = R; y = []
    for t in range(330, 640):
        a = t * R; y.append(np.corrcoef(x[a:a + b], H[a + d:a + d + b])[0, 1])
    y = np.array(y); hi = np.where(y > .9)[0] + 330; print(f"   seconds over 0.9: {hi.min()} to {hi.max() + 1}, {len(hi)} of them, lowest {y[hi - 330].min():.3f}; outside highest {np.delete(y, hi - 330).max():.3f}; HARVEST from {H0 + (hi.min() * R + d) / R:.0f} to {H0 + ((hi.max() + 1) * R + d) / R:.0f} s; loudness 6:05 and 6:40: {x[365 * R:368 * R].std():.4f} {x[400 * R:403 * R].std():.4f}")
for i in (0, 1):
    x = S[i][:, 0]; w = [x[t * R:(t + 10) * R] for t in range(20, 340, 20)]; print(f"SLIM {i} left, likeness with itself 1.9 s later: {np.median([np.corrcoef(x[t * R:(t + 10) * R], x[int((t + 1.9) * R + .5):int((t + 1.9) * R + .5) + 10 * R])[0, 1] for t in range(20, 340, 20)]):.3f}")
