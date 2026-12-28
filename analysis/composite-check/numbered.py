"""Pictures with one pixel for one clip, whose number is its place; and pictures that hold more pixels than the video shows. Each pixel is compared with the clip or frame of its own number.
OMP_NUM_THREADS=1 nice PY -B analysis/composite-check/numbered.py WORK > analysis/composite-check/numbered.txt      Also part A4: some clips of each series decoded anew."""
import csv, glob, os, re, subprocess, sys; sys.path.insert(0, "analysis/composite-check")
from lib import *
T = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/"
def yuv(c): y, u, v = ((np.asarray(c, float) - [16, 128, 128]) * 255 / [219, 224, 224]).T; return np.stack([y + 1.402 * v, y - .344136 * u - .714136 * v, y + 1.772 * u], 1).clip(0, 255)
def frames(p, vf=[]):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", p, "-map", "0:v:0", "-fps_mode", "passthrough", "-vf", "crop=iw/2:ih/2,scale=1:1:flags=area,format=rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout; return np.frombuffer(b, np.uint8).reshape(-1, 3).astype(np.float32)
def spread(n, c, size): V = np.full((size, 3), np.nan, np.float32); ok = n < size; V[n[ok]] = c[ok]; return V
def series(k): z = np.load(f"analysis/blends/data/clips-{k}.npz"); n = np.array([int(re.search(r"\d+", str(s))[0]) for s in z["stem"]]); return n, yuv(z["whole"]), z["stem"]
def go(name, P, ok, V, W=None):
    """V by number, NaN where there is no clip. Tries 8 turns and starts from -2W to +2W."""
    best = []
    for k in range(8):
        Q, o = turn(P, k), turn(ok, k); y, o = bright(Q).ravel(), o.ravel(); b = np.nanmean(np.where(np.isnan(V), np.nan, V), 1) if False else V.mean(1); m = None
        for s in range(-2 * Q.shape[1], 2 * Q.shape[1] + 1):
            i = np.arange(len(y)) + s; q = (i >= 0) & (i < len(b)) & o; q[q] &= ~np.isnan(b[i[q]])
            if q.sum() < 20: continue
            c = corr(y[q], b[i[q]])
            if m is None or abs(c) > abs(m[0]): m = (c, s)
        best.append(m or (0, 0))
    r = sorted(range(8), key=lambda k: -abs(best[k][0])); k = r[0]; c, s = best[k]; Q, o = turn(P, k), turn(ok, k).ravel(); i = np.arange(len(o)) + s; q = (i >= 0) & (i < len(V)) & o; q[q] &= ~np.isnan(V[i[q], 0]); x = Q.reshape(-1, 3)[q]; x = 255 - x if c < 0 else x; v = V[i[q]]
    d = verdict(x, v, np.flatnonzero(q) // Q.shape[1]); t = d["table"]; held = int((~np.isnan(V[:, 0])).sum()); rec = abs(c) >= .9 and abs(c) - abs(best[r[1]][0]) >= .1
    p = ["RGB".index(z) for z in d["best"]]; w = v[:, p] if d["verdict"].startswith("EXCH") else v; far = np.abs(x - w).max(1)
    print(f"\n== {name}   {P.shape[1]} x {P.shape[0]}, {held} clips or frames known\n   direction: {TURNS[k]}{', INVERTED' if c < 0 else ''} {abs(c):.3f}, start {s:+d}; next: {TURNS[r[1]]} {abs(best[r[1]][0]):.3f}   {'recognised' if rec else 'NOT RECOGNISED'}")
    print(f"   colours: {d['verdict']}. Colour strength {d['colour']}. Best {d['best']}: likeness, colour likeness, difference {t[d['best']]}; next {d['second']} {t[d['second']]}; as it is {t['RGB']}; strips {d['strips']}")
    print(f"   {q.sum()} pixels compared ({q.sum() / held:.2%} of the clips known); more than 24 levels off: {(far > 24).mean():.2%}; see-through pixels {(~ok).sum()}; pixels without a known clip {len(o) - q.sum()}", flush=True)
png = lambda n: pic(n if "/" in n else D + n)
print("A4. Clips decoded anew (middle half of the frame, all frames), against the colours used here: average difference in the order R G B, and in the next best order")
def anew(name, files, C_):
    d = {NAME(p): [] for p in PERMS}
    for f, c in zip(files, C_):
        x = frames(f)
        if len(x): x = np.median(x, 0); [d[NAME(p)].append(np.abs(x - np.asarray(c)[list(p)]).mean()) for p in PERMS]
    e = {k: np.mean(v) for k, v in d.items()}; o = sorted(e, key=e.get); print(f"   {name}: {len(d['RGB'])} clips, R G B {e['RGB']:.2f}, best {o[0]}, next {next(z for z in o if z != 'RGB')} {min(e[z] for z in e if z != 'RGB'):.2f}")
S = {}
for k, folder in (("EL", "EL series"), ("RIA", "RIA series"), ("LEE", "LEE series"), ("CAB", "CAB series"), ("MUL", "MUL series"), ("NIL", "NIL series"), ("April", "April 10 Twitter series")):
    n, c, st = series(k); S[k] = (n, c); i = np.linspace(0, len(n) - 1, 20).astype(int); anew(k, [f"{T}{folder}/{st[j]}.mp4" for j in i], c[i])
z = np.load("analysis/layout/tab.npz", allow_pickle=True); b = z["season"] == 99; bn, bc = z["num"][b].astype(int), z["rgb"][b].astype(np.float32); F = {int(m[1]): f for f in glob.glob("archive-org/first-channel-clips/brill/*.mp4") if (m := re.search(r"BRILL (\d+)", f))}; j = [i for i in np.linspace(0, len(bn) - 1, 40).astype(int) if bn[i] in F]; anew("BRILL", [F[bn[i]] for i in j], bc[j])
rows = [r for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["series"] == "unnamed" and r["r"]]; ID = {f.rsplit(".", 1)[0][-11:]: f for f in glob.glob("archive-org/first-channel-clips/original/**/*.mp4", recursive=True)}; q = [r for r in rows[::1200] if r["youtube_id"] in ID]; anew("original series", [ID[r["youtube_id"]] for r in q], [[float(r[c]) for c in "rgb"] for r in q])
for k, f, size in (("EL", "El_partial_composite.png", 4900), ("RIA", "Ria_partial_composite.png", 624), ("LEE", "Lee_combined.png", 16384), ("LEE", "LEE_composite.png", 16384), ("CAB", "cab.n25.full.png", 1024), ("MUL", "MUL_composite.png", 4096), ("NIL", "NIL_composite_combined.png", 30663)): go(f, *png(f), spread(*S[k], size))
BR = spread(bn, bc, 100000); go("BRILL_composite.full.png", *png("BRILL_composite.full.png"), BR); go("june_22_brill_composite.jpg, against the BRILL clips", *png("june_22_brill_composite.jpg"), BR)
def place(x, f, ph, n): V = np.full((n, 3), np.nan, np.float32); p = np.floor(np.arange(len(x)) * f / 30 + ph).astype(int); k = (p >= 0) & (p < n); V[p[k]] = x[k]; return V
go("june_22_LOCK_version.png, against LOCK", *png("june_22_LOCK_version.png"), place(rgb("one-offs/lock.rgb"), 38, .35, 62500))
go("june_22_brill_composite.jpg, against BRILL 49999", *png("june_22_brill_composite.jpg"), place(rgb("one-offs/brill-49999-long.rgb"), 38, .35, 50000))
H = rgb("one-offs/harvest.rgb")[:525000].reshape(700, 750, 3)[:, ((np.arange(700) + .5) * 750 / 700).astype(int)].reshape(-1, 3)
for f in ("DEPTH_composite.png", "analysis/depth/DEPTH-172-rows-filled.png", "analysis/depth/DEPTH-172-rows-gaps-blue.png"): go(f + ", against the top of HARVEST", *png(f), H[:172 * 700])
dc = [r for r in csv.DictReader(open("analysis/depth/clips.tsv"), delimiter="\t") if r["depth_number"].isdigit()]; V = np.full((172 * 700, 3), np.nan, np.float32)
for r in dc:
    for c in range(4):
        h = r[f"colour_{c + 1}"]
        if len(h) == 6 and int(r["depth_number"]) * 4 + c < len(V): V[int(r["depth_number"]) * 4 + c] = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
go("DEPTH_composite.png, against the clips of the joined video", *png("DEPTH_composite.png"), V)
P, ok = png("POINT_composite.full.png"); V = np.full((5819 * 44, 3), np.nan, np.float32); po = list(csv.DictReader(open("transcripts/twitter/point-positions.csv", encoding="utf-8")))[::16]
for r in po:
    x = frames(f"{T}POINT series/{r['file']}")
    if len(x) == 132: n = int(r["position"]); V[n * 44:n * 44 + 44] = x[1::3]
go("POINT_composite.full.png, against every 16th saved clip", P, ok, V)
fm = [frames(f"{T}FMI series/♐FMI {i}.mp4") for i in range(16)]; np.savez(sys.argv[1] + "/fmi.npz", **{str(i): x for i, x in enumerate(fm)}); print("\nFMI frames", [len(x) for x in fm]); go("FMI_93s.full.png", *png("FMI_93s.full.png"), np.concatenate(fm))
