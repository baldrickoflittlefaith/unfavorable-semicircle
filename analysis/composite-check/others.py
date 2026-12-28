"""The rest: overlays of all frames, reduced previews beside their full files, April 10, CAB 393, STRAND, QUOT enlarged, MOTH, DELOCK.
OMP_NUM_THREADS=1 nice PY -B analysis/composite-check/others.py WORK > analysis/composite-check/others.txt"""
import sys, subprocess, os; sys.path.insert(0, "analysis/composite-check")
from lib import *
from resized import compare
from numbered_lib import T, frames, series
from native import analyse, say
j = lambda d: json.dumps(d, default=str)
def video(p, w=None):
    w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip().strip(",").split(",")[:2])
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", p, "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout; return np.frombuffer(b, np.uint8).reshape(-1, h, w, 3)
O = "one-offs/"
print("1. OVERLAYS of all frames: highest value and average of each pixel, against the picture")
for f, p in ((D + "REDLOC_composite.png", glob.glob(O + "second-channel/REDLOC-*.webm")[0]), (D + "crimp.n25.full.png", glob.glob(O + "second-channel/♐CRIMP-*.webm")[0]), (D + "rate.n25.full.png", O + "stabilitory-newing/RATE.webm"), ("analysis/widths-and-delock/pictures/delock-still-colour.png", glob.glob(O + "first-channel/♐DELOCK-*.mp4")[0]), ("analysis/widths-and-delock/pictures/delock-still-lines-filled.png", glob.glob(O + "first-channel/♐DELOCK-*.mp4")[0])):
    v = video(p); P, ok = pic(f); P[~ok] = 0
    for n, R in (("highest", v.max(0)), ("average", v.astype(np.float32).mean(0) if len(v) < 20000 else 0), ("middle", np.median(v[::max(1, len(v) // 400)], 0))): d = compare(P, R.astype(np.float32), 2); print(f"  {f.split('/')[-1]} against the {n} of {len(v)} frames: {j(d)}", flush=True)
print("\n2. THE PICTURE SHOWN beside its full file")
for f in sorted(glob.glob(D + "*.full.*")):
    for e in (".png", ".jpg", ".PNG", ".webp"):
        q = re.sub(r"\.full\.\w+$", e, f)
        if os.path.exists(q) and not re.search("3-?[dD]|audio|LOCK_GSM|LOCUS_comp|MOTH|unknown|slide|pattern", f):
            P, a = pic(q); R, b = pic(f); P[~a] = 0; R[~b] = 0; d = compare(P, R, 2); print(f"  {os.path.basename(q)}: {d['direction']} {d['score']} (next {d['next_score']}); {d['colours']}; best {d['best']} {d['best_scores']}, next {d['second']} {d['second_scores']}", flush=True)
print("\n3. RECURSIVE pictures against one copy")
P, a = pic(D + "recursive_REDLOC.png"); R, b = pic(D + "REDLOC_composite.png"); P[~a] = 0; R[~b] = 0; print("  recursive_REDLOC size", P.shape, "REDLOC", R.shape)
print("\n4. STRAND: the two clips held, in the community's picture"); P, a = pic(D + "Strand_599.full.png"); F = Finder(bright(P.reshape(-1, 3)))
for p in sorted(glob.glob("sources/web-finds/youtube-reuploads/*.m*")) + sorted(glob.glob(T + "*STRAND*")) + sorted(glob.glob(O + "twitter/**/*STRAND*", recursive=True)):
    if os.path.getsize(p) > 60e6: continue
    x = frames(p)
    if len(x) < 300: continue
    s = F.scores(bright(x[100:300])); 
    if s is None: continue
    i = int(np.argmax(np.abs(s))); v = verdict(P.reshape(-1, 3)[i:i + 200], x[100:300], np.arange(200)); print(f"  {os.path.basename(p)}: {len(x)} frames; 200 frames lie at {i} with {s[i]:.3f}; {v['verdict']} strength {v['colour']} {j(v['table'][v['best']])}, next {v['second']} {j(v['table'][v['second']])}")
print("\n5. APRIL 10: every frame of every clip, in the order of the numbers"); n, c, st = series("April"); o = np.argsort(n); x = [frames(f"{T}April 10 Twitter series/{st[i]}.mp4") for i in o]; V = np.concatenate(x); print("  clips", len(x), "frames", len(V)); P, a = pic(D + "April10square.png"); say(analyse(P, a, V, "April10square.png")[0])
y = np.repeat(np.arange(len(x)), [len(q) for q in x]); q = P.reshape(-1, 3); ch = np.flatnonzero(np.abs(np.diff(q, axis=0)).max(1) > 6); print("  colour changes in the picture:", len(ch), "; the first runs:", np.diff(np.r_[0, ch + 1])[:12].tolist())
print("\n6. CAB393: every frame of every clip"); n, c, st = series("CAB"); o = np.argsort(n); V = np.concatenate([frames(f"{T}CAB series/{st[i]}.mp4") for i in o]); print("  frames", len(V)); P, a = pic(D + "CAB393.png"); say(analyse(P, a, V, "CAB393.png")[0])
print("\n7. MOTH_composite.full.png, 12 rows of its first 30 and of its middle, against MOTH 0 and the video that belongs there"); P, a = pic(D + "MOTH_composite.full.png"); print("  size", P.shape, "pixels", a.sum()); L = [np.fromfile(C + f"series/moth-{k}.rgb", np.uint8).reshape(-1, 3) for k in range(0, 56) if os.path.exists(C + f"series/moth-{k}.rgb")]; e = np.cumsum([0] + [len(q) for q in L]); print("  frames in the videos held", e[-1])
W = P.shape[1]
for r in list(range(0, 30, 6)) + [500, 1000, 1372, 2000, 2500, 2742]:
    k = int(np.searchsorted(e, min(r * W, e[-1] - 1), "right") - 1); best = None
    for m in sorted({max(0, k - 1), k, min(len(L) - 1, k + 1)}):
        s = Finder(bright(L[m].astype(np.float32))).scores(bright(P[r, 2000:4000])); i = int(np.argmax(np.abs(s)))
        if best is None or abs(s[i]) > abs(best[0]): best = (s[i], m, i)
    v = verdict(P[r, 2000:4000], L[best[1]][best[2]:best[2] + 2000].astype(np.float32), np.zeros(2000)); print(f"  row {r}: video in place {best[1]}, frame {best[2]}, {best[0]:.3f}; {v['verdict']} {j(v['table'][v['best']])}, next {v['second']} {j(v['table'][v['second']])}; place in all {e[best[1]] + best[2]}, {r * W + 2000} if all are laid end to end", flush=True)
