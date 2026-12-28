"""The main numbers of the BRILL page, measured again from the saved files by separate code. Needs numpy, Pillow and ffmpeg. From the project folder:
nice python3 -B analysis/brill-page/v2/fresh.py > analysis/brill-page/v2/fresh.txt
Marks, written before the first run: A main colour of 60 clips read from the video files within 3 levels of the table; C recovered colours fit the 2022 picture at 0.95 or more, and best without displacement."""
import csv, glob, gzip, random, subprocess, collections as C, numpy as np
from PIL import Image
cor = lambda a, b: float(np.corrcoef(a, b)[0, 1])
R = sorted((int(r["number"]), int(r["time_utc_epoch"]), r["char"]) for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["series"] == "brill")
z = np.load("analysis/layout/tab.npz", allow_pickle=True); s = z["season"] == 99; col = dict(zip(z["num"][s].tolist(), z["rgb"][s].astype(float)))
pic = np.asarray(Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg").convert("RGB")).astype(float).reshape(-1, 3); G = pic.mean(1)
held = {r[0] for r in R}; gone = [n for n in range(29274) if n not in held]
print(f"numbers 0 to {R[-1][0]}: {len(held)} held, {len(gone)} missing; colours in the table {len(col)}")
files = {int(f.split("BRILL ")[1].split("-")[0]): f for f in glob.glob("archive-org/first-channel-clips/brill/*.mp4")}; print("clip files found:", len(files))
random.seed(25); d = []
for n in random.sample(sorted(files), 60):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-threads", "1", "-ss", "2", "-i", files[n], "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 3); d.append(np.abs(np.median(a, 0) - col[n]).max())
print(f"A. 60 clips read again: {len(a)} pixels in a frame, largest difference from the table {max(d):.0f} levels")
n = np.array(sorted(col)); x = np.array([col[k].mean() for k in n])
print("B. brightness against the picture of 2022, moved by 0, 1, 5, 500 places:", *(f"{cor(x, G[n + o]):.3f}" for o in (0, 1, 5, 500)), "| red, green, blue:", *(f"{cor(np.array([col[k][c] for k in n]), pic[n, c]):.3f}" for c in range(3)))
full = np.full(29274 + 5000, np.nan); full[n] = x; lag = {}
for o in range(2, 5001):
    a, b = full[:29274 - o], full[o:29274]; k = ~np.isnan(a + b); lag[o] = cor(a[k], b[k])
b = sorted(range(100, 1901), key=lag.get)[::-1][:3]; print("   width from the videos alone, best three distances from 100 to 1,900:", [(o, round(lag[o], 3)) for o in b], "| best more than 50 from 1,000:", round(max(lag[o] for o in range(100, 1901) if abs(o - 1000) > 50), 3))
F = [l.rstrip("\n").split("\t") for l in gzip.open("analysis/lost-frames/lost-frames.tsv.gz", "rt") if l[0].isdigit()]
for src in ("BRILL 49999", "BRINE, colour only"):
    m = np.array([int(f[0]) for f in F if f[1] == "lost" and f[2] == src]); y = np.array([[float(v) for v in f[3:6]] for f in F if f[1] == "lost" and f[2] == src]).mean(1)
    s1 = sorted(((cor(y, G[m + o]), o) for o in range(-60, 61)), reverse=True)[:2]; print(f"C. lost numbers 29274 to 40220, colours from {src}: {len(m)}; likeness with the picture of 2022 {cor(y, G[m]):.3f}; best two displacements of -60 to 60: {[(o, round(c, 3)) for c, o in s1]}; middle difference {np.median(np.abs(y - G[m])):.1f} levels")
T = sorted((t, k, c) for k, t, c in R); w = np.array([b[0] - a[0] for a, b in zip(T, T[1:])]); print(f"D. pauses over ten minutes: {(w > 600).sum()}, longest {w.max() / 60:.0f} minutes; middle {np.median(w):.0f} s")
L = {l.split("\t")[0]: float(l.split("\t")[1]) for l in open("analysis/mnat-repo/first/voice_lengths.tsv") if l.split("\t")[1].replace(".", "").isdigit()}
def trimmed(v): v = np.sort(v); return v[:int(len(v) * .9)].mean()
# added after the first run, whose control was 0.25: the same with only the pauses between two consecutive numbers in the right order
for only, name, shift in ((False, "before", 1), (False, "after", 0), (True, "before", 1), (True, "after", 0)):
    g = C.defaultdict(list)
    for i, p in enumerate(w):
        if not only or T[i + 1][1] == T[i][1] + 1: g[T[i + shift][2]].append(p)
    print(f"   {'consecutive numbers only' if only else 'all pauses in the order of time'}, {sum(map(len, g.values()))} pauses:", end="")
    K = [k for k in L if k in g and len(k) == 1]; y = np.array([trimmed(np.array(g[k])) for k in K]); l = np.array([L[k] for k in K]); print(f"   pause {name} a video against the length of its recording: {cor(y, l):.3f} over {len(K)} characters, {np.polyfit(l, y, 1)[0]:.1f} s for 1 s; 8: {y[K.index('8')]:.2f}, Y: {y[K.index('Y')]:.2f}")
c = C.Counter(r[2] for r in R); p = {r[0]: r[2] for r in R}; print(f"E. sounds: {len(c)}, {min(c.values())} to {max(c.values())} times each; twice in a row {sum(p[k] == p.get(k + 1) for k in p)} of {sum(k + 1 in p for k in p)}")
order = [k for _, k, _ in T]; rank = {k: i for i, k in enumerate(sorted(held))}; pl = np.array([i - rank[k] for i, k in enumerate(order)]); print(f"F. places late by the file time: 5 or more {np.sum(pl >= 5)}, 20 or more {np.sum(pl >= 20)}, most {pl.max()} (BRILL {order[int(pl.argmax())]})")
print(f"G. numbers 29274 to 40220: {40220 - 29274 + 1}; the database's 40,010 BRILL videos less {len(held)} held leave {40010 - len(held)}; so {40221 - 40010} numbers up to 40220 had no video, {len(gone)} of them up to 29273 ({len(gone) / 29274:.2%}) and {40221 - 40010 - len(gone)} after ({(40221 - 40010 - len(gone)) / 10947:.2%})")
