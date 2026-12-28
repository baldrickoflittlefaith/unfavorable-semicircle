"""C: the two times of the BRILL files, by number. nice PYTHON -B analysis/brill-page/clocks.py > analysis/brill-page/clocks.txt     (reads the header of 29,158 files)
The file time comes from analysis/videos.csv: 203 files from 21065 on were unpacked again and no longer carry it."""
import csv, os, struct, numpy as np
V = {int(r["number"]): int(r["time_utc_epoch"]) for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["series"] == "brill"}
d = "archive-org/first-channel-clips/brill/"; T = {}
for f in os.listdir(d):
    if not f.endswith(".mp4"): continue
    n = f[:-16].replace("♐", "").replace("BRILL", "").strip()
    if not n.isdigit() or int(n) > 29273: continue
    with open(d + f, "rb") as h: b = h.read(200000); i = b.find(b"mvhd")
    if i < 0: b = open(d + f, "rb").read(); i = b.find(b"mvhd")
    v = b[i + 4]; t = struct.unpack(">Q" if v else ">I", b[i + 8:i + (16 if v else 12)])[0] - 2082844800 if i > 0 else 0
    T[int(n)] = (V[int(n)], max(t, 0))
n = np.array(sorted(T)); F = np.array([T[k][0] for k in n]); H = np.array([T[k][1] for k in n]); has = H > 0
print(len(n), "files,", has.sum(), "with a time in the header, numbers", n[has].min(), "to", n[has].max(), "; before 21002:", (has & (n < 21002)).sum(), "of", (n < 21002).sum(), "; from 21002:", (has & (n >= 21002)).sum(), "of", (n >= 21002).sum())
def late(t, name):
    o = np.argsort(t, kind="stable"); r = np.empty(len(t), int); r[o] = np.arange(len(t)); m = r - np.arange(len(t)); w = np.diff(t) < 0
    print(f"{name}: {len(t)} videos, wrong neighbours {w.sum()}; places late: " + ", ".join(f"{a} or more {(m >= a).sum()}" for a in (2, 5, 10, 20, 100)) + f"; most {m.max()}, early by 5 or more {(m <= -5).sum()}"); return m
m = late(F, "file time, all"); print("latest by the file time (number: places late):", ", ".join(f"{n[i]}: {m[i]}" for i in np.argsort(-m, kind="stable")[:15])); a = late(F[has], "file time, those with a header time"); b = late(H[has], "header time")
k = n[has]; print("latest by the header time (number: places late):", ", ".join(f"{k[i]}: {b[i]}" for i in np.argsort(-b, kind="stable")[:15]))
L = {r[0]: float(r[1]) for r in (l.split("\t") for l in open("analysis/mnat-repo/first/voice_lengths.tsv", encoding="utf-8"))}
ch = {int(r["number"]): r["char"] for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["series"] == "brill"}
for name, t in (("file", F), ("header", H)):
    ok = (np.diff(n) == 1) & (np.diff(t) > 0) & (np.diff(t) < 60) & (t[1:] > 0) & (t[:-1] > 0); gap = np.diff(t); c = np.array([ch[x] for x in n])
    for nm, s in (("before", c[1:]), ("after", c[:-1])):
        q = [(L[x], np.sort(gap[ok & (s == x)])[:int(.9 * (ok & (s == x)).sum())].mean()) for x in L]; q = np.array(q)
        print(f"pause {nm} a video by the {name} time: likeness with the length of the recording {np.corrcoef(q.T)[0, 1]:.3f}, slope {np.polyfit(q[:, 0], q[:, 1], 1)[0]:.1f} s of pause for 1 s of recording, {ok.sum()} pauses")
