"""T3: do the bars of the newing channel's BROTHER 31 grow where the main channel's BROTHER 31 flickers? nice PYTHON -B analysis/reddit-reading/brother31.py > analysis/reddit-reading/brother31.txt"""
import glob, subprocess, re, numpy as np
def read(f):
    p = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout
    return np.frombuffer(p, np.uint8).reshape(-1, 50, 50, 3)
def persec(x, k, n): return np.array([x[i * k:(i + 1) * k].mean() if len(x) > i * k else np.nan for i in range(n)])
a = read(glob.glob("archive-org/unfavorablesemicircle_201912/youtube2/♐BROTHER 31-*.webm")[0]); m = np.median(a, axis=(1, 2)).astype(float); fl = np.r_[0, np.abs(np.diff(m, axis=0)).mean(1)]
F = persec(fl, 60, 180); F = np.where(np.isfinite(F), F, np.nanmean(F)); print("main 31:", len(a), "frames; flicker for each second of the bars video, middle", np.median(F).round(1), "range", F.min().round(1), F.max().round(1), "; the main video ends at second", len(a) / 60)
B = {}
for f in glob.glob("stabilitory-newing-BROTHER/⊕ BROTHER *.webm"):
    n = re.search(r"BROTHER (\d+)-", f); v = read(f).max(3).astype(float); bg = np.median(v, axis=(1, 2), keepdims=True)
    B[int(n[1])] = persec((np.abs(v - bg) > 40).mean((1, 2)), 30, 180)
def cor(x, y):
    k = np.isfinite(x) & np.isfinite(y); return np.corrcoef(x[k], y[k])[0, 1] if k.sum() > 60 and x[k].std() > 0 and y[k].std() > 0 else np.nan
own = cor(F, B[31]); s = np.array([cor(np.roll(F, i), B[31]) for i in range(1, 180)]); o = {n: cor(F, b) for n, b in B.items() if n != 31}; w = np.array([c for c in o.values() if c == c])
print("bars of 31 by 10 seconds:", np.nanmean(B[31].reshape(18, 10), 1).round(3).tolist()); print("flicker by 10 seconds:  ", F.reshape(18, 10).mean(1).round(1).tolist())
print(f"correlation at the same time {own:.3f}; shifts as high or higher {(s >= own).mean():.3f} (best {np.nanmax(s):.3f}); other videos as high or higher {(w >= own).sum()} of {len(w)} (best {w.max():.3f})")
print("ten seconds with the largest rise of the bars:", np.argsort(-np.nan_to_num(np.diff(B[31])))[:10].tolist(), "; with the largest rise of the flicker:", np.argsort(-np.diff(F))[:10].tolist())
