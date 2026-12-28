"""sound.py ASM.npz POINTS.tsv PACKAGE START OUTFOLDER : HOLDOUT's long sound as read back, for listening, with its measurements, and a picture of its points beside a public Blueprint package (START = byte of the package at point 0). Reconstruction of this project, not a file of the maker."""
import sys, wave, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
d = np.load(sys.argv[1]); out = sys.argv[5].rstrip("/")+"/"; x = np.stack([d["x1"], d["x3"]], 1); m = np.isfinite(x); X = np.where(m, x, 0); on = m.all(1); r = np.ones(len(X))
e = np.flatnonzero(np.diff(np.r_[0, on, 0])); 
for a, b in zip(e[::2], e[1::2]): q = min(20, (b-a)//2); r[a:a+q] = np.arange(q)/q; r[b-q:b] = np.arange(q)[::-1]/q
X = X*r[:, None]; g = 29000/np.quantile(abs(X[on]), .9999); Y = np.clip(X*g, -32767, 32767).astype("<i2")
for rate, nm in ((44100, "reconstruction-44100"), (11025, "reconstruction-four-times-slower")):
    w = wave.open(out+nm+".wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(rate); w.writeframes(Y.tobytes()); w.close()
L = 44106.16/35.28; AL = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ "
print("%d moments, %.3f s at 44,100 a second; %.0f %% present, the rest are gaps (silence in the files); gain %.2f" % (len(X), len(X)/44100, 100*on.mean(), g)); print("gaps (seconds at 44,100):", " ".join("%.3f-%.3f" % (b/44100, c/44100) for b, c in zip(np.r_[0, e[1::2]], np.r_[e[::2], len(X)]) if c-b > 100))
x1 = d["x1"]; s = np.array([np.nanstd(x1[int(k*L)+20:int((k+1)*L)-20]) if AL[k] in "abcdefghilnorstuvzABF" else np.nan for k in range(53)]); print("height (rms) of the sounding channel per noise:", " ".join("%s %.0f" % (AL[k], s[k]) for k in range(53) if np.isfinite(s[k])))
z = x1[:26250]; z = z[np.isfinite(z)]; print("a to u: %.0f %% of the numbers at or above -1,280 (5 units of the high byte); mean %.0f, spread %.0f" % (100*np.mean(z >= -1280), z.mean(), z.std())); from scipy.signal import welch
f, p = welch(np.where(np.isfinite(x1), x1, 0)[:26250], 44100, nperseg=2048); q = p.copy(); print("share of the power by band, Hz:", " ".join("%d-%d %.0f%%" % (a, b, 100*p[(f >= a) & (f < b)].sum()/p.sum()) for a, b in ((0, 300), (300, 3400), (3400, 5500), (5500, 6500), (6500, 22051)))); c = (f > 5700) & (f < 6250); print("strongest place between 5,700 and 6,250 Hz: %.0f Hz, %.0f times the middle of 4,500 to 5,500" % (f[c][p[c].argmax()], p[c].max()/np.median(p[(f > 4500) & (f < 5500)])))
P = np.array([float(l.split("\t")[1]) for l in open(sys.argv[2]) if l[0].isdigit()]); b = np.fromfile(sys.argv[3], "i1"); S = int(sys.argv[4]); a0, a1 = 4590, 4860
fig, ax = plt.subplots(2, 1, figsize=(13, 7)); t = np.arange(len(x1))/44100
for q, c, n in (("x1", "#1f5fa8", "channel 1"), ("x3", "#c8641e", "channel 2")): ax[0].plot(t, d[q]-(0 if q == "x1" else 45000), color=c, lw=.4, label=n)
for a, c in zip(np.r_[0, e[1::2]], np.r_[e[::2], len(X)]):
    if c-a > 100: ax[0].axvspan(a/44100, c/44100, color="#dddddd", lw=0)
ax[0].set_yticks([]); ax[0].set_xlabel("seconds, if 44,100 numbers a second (gray: no noise in the video, content unknown)"); ax[0].legend(loc="upper right"); ax[0].set_title("The long sound behind HOLDOUT, as read back by this project")
i = np.arange(a0, a1); ax[1].plot(i, b[S+i], color="#c8641e", lw=1, label="bytes of a public Blueprint package"); ax[1].plot(i, P[i], ".", color="#1f5fa8", ms=5, label="points read from HOLDOUT"); ax[1].legend(loc="upper right"); ax[1].set_xlabel("place in the sound, one point for each byte"); ax[1].set_ylabel("value of the byte"); plt.tight_layout(); plt.savefig(out+"points-and-package.png", dpi=110)
j = i[np.isfinite(P[i])]; print("points %d to %d against the package: likeness %.3f" % (a0, a1, np.corrcoef(P[j], b[S+j])[0, 1]))
