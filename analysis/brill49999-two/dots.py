"""dots.py WEBM MP4 : 3d and 3e of CHECKS.txt, the stray dots in both copies of the long BRILL 49999."""
import subprocess, sys, numpy as np
from scipy.ndimage import maximum_filter
def dec(f):
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:v:0", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE); return np.frombuffer(p.stdout.read(), "u1").reshape(-1, 50, 50, 3)
def dots(X):
    H = np.zeros(X.shape[:3], "u1"); D = np.zeros(X.shape[:3], bool)
    for a in range(0, len(X), 1000):
        x = X[a:a + 1000].astype("i2"); y = x.reshape(len(x), -1, 3); h = np.abs(x - np.median(y, 1).astype("i2")[:, None, None]).max(3); H[a:a + 1000] = h; D[a:a + 1000] = (h > 10) & (h == maximum_filter(h, (0 or 1, 5, 5)))
    return H, D
V = {"WebM": dots(dec(sys.argv[1])), "MP4": dots(dec(sys.argv[2]))}; near = lambda D: maximum_filter(D, (1, 3, 3)); N = {k: near(v[1]) for k, v in V.items()}; n = len(N["WebM"])
for k, o in (("WebM", "MP4"), ("MP4", "WebM")):
    H, D = V[k]; print(f"3d. {k}: {D.sum() / n:.2f} dots a frame, middle height {np.median(H[D]):.0f}; also in the {o}: {100 * N[o][D].mean():.1f} %, luck {100 * N[o][50:][D[:-50]].mean():.1f} %; of those over 40 levels {100 * N[o][D & (H > 40)].mean():.1f} %")
    for j in (1, 2, 3, 5, 50): b = D[:-j] & D[j:]; print(f"3e.    {k}: again at the same pixel {j} later {100 * b.sum() / D[:-j].sum():.2f} %; height then against before, middle {np.median(H[j:][b] / H[:-j][b]):.2f}; of these also so in the {o}: {100 * (N[o][:-j] & N[o][j:])[b].mean():.1f} %")
Hm, Dm = V["MP4"]; Hw = V["WebM"][0]; Q = Dm & (Hm > 40) & ~N["WebM"]; Q[-50:] = False; t, y, x = np.nonzero(Q); a = Hw[t, y, x].astype(int); b = Hw[t + 50, y, x].astype(int)
print(f"3f. strong dots of the MP4 without a dot in the WebM: {len(t)}; height of the WebM there, middle {np.median(a):.0f} (quarters {np.percentile(a, 25):.0f} to {np.percentile(a, 75):.0f}), 50 frames later {np.median(b):.0f}; higher in {100 * (a > b).sum() / (a != b).sum():.1f} % of unequal pairs; within 2 pixels of another shared dot: {100 * maximum_filter(Dm & N['WebM'], (1, 7, 7))[t, y, x].mean():.1f} %, luck {100 * maximum_filter(Dm & N['WebM'], (1, 7, 7))[t + 50, y, x].mean():.1f} %")
