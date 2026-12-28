"""One clean set of pictures at their true sizes.   nice PY -B analysis/shared-sources/build.py   (project folder; numpy and Pillow)
Writes set.npz (one array each, height x width x 3, int16, -1 = pixel never shown) and set.tsv (size, source, script, remarks).
The rules for frames come from analysis/speckle/build.py, analysis/twitter-pages/draw.py, analysis/second-pages/bring.py and analysis/woven-sources/common.py."""
import numpy as np, sys, re, csv, subprocess
from PIL import Image
sys.path.insert(0, "analysis/layout"); sys.path.insert(0, "analysis/twitter-pages")
C = "viewer/composites/"; O = C + "one-offs/"; S = C + "series/"; D = "sources/community-wiki/docs/"; W = "analysis/widths-and-delock/data/"; H = "analysis/shared-sources/"
r = lambda *n: np.concatenate([np.fromfile(i, np.uint8).reshape(-1, 3) for i in n]).astype(np.float32)
png = lambda n: np.asarray(Image.open(n).convert("RGB")).astype(np.float32)
def place(a, f, ph, n):
    g = np.full((n, 3), np.nan, np.float32); p = np.floor(np.arange(len(a)) * f / 30 + ph).astype(int); ok = (p < n) & (p >= 0); g[p[ok]] = a[ok]; return g
def first(a, f, n):
    d = np.abs(np.diff(a, axis=0)).max(1) > 6; best = None
    for ph in np.arange(0, 1, 1 / 60):
        s = np.floor(np.arange(len(a)) * f / 30 + ph + 1e-9).astype(int); w = d[np.diff(s) == 0].mean()
        if best is None or w < best[0]: best = (w, s - s[0])
    s = best[1]; m = s[-1] + 1; n = n or m; c = np.bincount(s, minlength=m); g = np.stack([np.bincount(s, a[:, k], m) / c for k in range(3)], 1)
    return (g[:n] if m >= n else np.r_[g, np.full((n - m, 3), np.nan)]).astype(np.float32)
def rgb(y):
    y, u, v = np.asarray(y, np.float32).T; y = (y - 16) * 255 / 219; u = (u - 128) * 255 / 224; v = (v - 128) * 255 / 224
    return np.clip(np.stack([y + 1.402 * v, y - .344136 * u - .714136 * v, y + 1.772 * u], 1), 0, 255)
yuv = lambda n: rgb(np.load(W + n + ".yuv.npy"))
P, T = {}, []
def add(name, a, w, h, group, kind, source, script, note="", step=(1, 1)):
    a = np.asarray(a, np.float32).reshape(-1, 3); a = a[:w * h] if len(a) >= w * h else np.r_[a, np.full((w * h - len(a), 3), np.nan, np.float32)]
    q = np.where(np.isnan(a), -1, np.round(np.clip(a, 0, 255))).astype(np.int16).reshape(h, w, 3); P[name] = q
    T.append([name, w, h, group, kind, "%.3f" % (q[..., 0] >= 0).mean(), f"{step[0]}x{step[1]}", source, script, note]); print(*T[-1], sep=" | ", flush=True)
sp, tw, ws = "analysis/speckle/build.py", "analysis/twitter-pages/draw.py", "analysis/woven-sources/common.py"
add("LOCK", png(D + "june_22_LOCK_version.png"), 250, 250, "LOCK", "exact", "LOCK (2022 copy)", sp)
add("RELOCK", place(r(O + "relock.rgb"), 38, .35, 62500), 250, 250, "RELOCK", "exact", "RELOCK", sp, "one pixel in five lost")
add("BRILL", png(D + "june_22_brill_composite.jpg"), 1000, 1000, "BRILL", "exact", "BRILL (2022 copy, JPEG)", sp)
add("BRILL 49999", place(r(O + "brill-49999-long.rgb"), 38, .35, 50000), 1000, 50, "BRILL 49999", "exact", "BRILL 49999, long", sp)
add("BRINE", np.concatenate([place(r(C + f"brine/{i}.rgb"), 55.5, -2.8, 10000) for i in range(16)]), 1000, 160, "BRINE", "exact", "BRINE 0 to 15", sp)
def clips(k, w, h):
    z = np.load(f"analysis/blends/data/clips-{k}.npz"); n = np.array([int(re.match(rf"♐{k} (\d+)", s)[1]) for s in z["stem"]]); g = np.full((w * h, 3), np.nan, np.float32); ok = n < w * h; g[n[ok]] = rgb(z["whole"])[ok]; return g
add("NIL", clips("NIL", 1000, 31), 1000, 31, "NIL", "exact", "NIL, clips held", tw, "clips held only")
add("BROTHER", np.concatenate([first(r(S + f"brother-{i}.rgb"), 23, None) for i in range(32)]), 512, 512, "BROTHER", "exact", "BROTHER 0 to 31", sp)
add("CLEAN", np.concatenate([place(r(S + f"clean-{i}.rgb"), 31, .35, 32771) for i in range(8)]), 512, 512, "CLEAN", "likely", "CLEAN 0 to 7", sp)
# FOND, by columns
F = np.concatenate([first(r(S + f"fond-{i}.rgb"), 4, 5700) for i in range(8)]).reshape(228, 200, 3); f = F[30:220] - F[30:220].mean(0); band = np.median(f, 1); s = np.array([np.corrcoef(f[:, x].ravel(), band.ravel())[0, 1] for x in range(200)]) > .5
for n, c in (("FOND bands", s), ("FOND lines", ~s)): add(n, F[:, c], int(c.sum()), 228, "FOND", "woven part", "FOND 0 to 7", ws, "every second column", (1, 2))
# GOLDEN and HARVEST: panels, first picture (second's places empty) and second picture (closed up)
G = r(O + "golden.rgb")[:769 * 769].reshape(769, 769, 3); h7 = r(O + "harvest.rgb").reshape(700, 750, 3)[:, np.arange(750) % 15 != 8]
def panels(a, name, boxes, whole=True):
    o = np.zeros(a.shape[:2], bool); y, x = np.mgrid[:a.shape[0], :a.shape[1]]; grid = (y % 2 == 1) & (x % 2 == 1)
    for k, (y0, y1, x0, x1), w in boxes:
        if w: o[y0:y1, x0:x1] |= grid[y0:y1, x0:x1]
    b = a.copy(); b[o] = np.nan
    add(name, b, a.shape[1], a.shape[0], name, "exact", name, ws, "whole; places of the second picture empty")
    for k, (y0, y1, x0, x1), w in boxes:
        add(f"{name} {k}" + (", first" if w else ""), b[y0:y1, x0:x1], x1 - x0, y1 - y0, name, "woven part" if w else "panel", name, ws, f"rows {y0}-{y1 - 1}, columns {x0}-{x1 - 1}")
        if w: q = a[y0:y1, x0:x1][(1 - y0) % 2::2, (1 - x0) % 2::2]; add(f"{name} {k}, second", q, q.shape[1], q.shape[0], name, "woven part", name, ws, "every second pixel of every second row, closed up", (2, 2))
panels(G, "GOLDEN", [("top left", (0, 376, 0, 384), 1), ("top right", (0, 376, 386, 769), 1), ("bottom left", (386, 674, 0, 384), 1), ("bottom right", (386, 674, 386, 769), 1), ("strip", (676, 769, 0, 769), 1)])
panels(h7, "HARVEST", [("top left", (2, 320, 0, 372), 1), ("top right", (2, 323, 376, 700), 0), ("bottom", (328, 627, 0, 700), 0)])
t = np.asarray(Image.open("sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png").convert("RGBA")).astype(np.float32)
add("DEPTH", np.where(t[..., 3:] > 0, t[..., :3], np.nan), 700, 172, "DEPTH", "exact", "DEPTH, tomasf's composite of the clips", sp)
J = r(O + "jalvinsach.rgb").reshape(500, 500, 3)[4:]
add("JALVINSACH even rows", J[::2], 500, 248, "JALVINSACH", "woven part", "JALVINSACH", ws, "from row 4", (2, 1)); add("JALVINSACH odd rows", J[1::2], 500, 248, "JALVINSACH", "woven part", "JALVINSACH", ws, "from row 5", (2, 1))
add("BROAD", r(*[S + f"broad-{i}.rgb" for i in range(10)]), 1000, 1000, "BROAD", "exact", "BROAD 0 to 9", sp)
add("RAPID", r(O + "rapid.rgb"), 500, 500, "RAPID", "likely", "RAPID", sp, "two layers, not separated")
add("LOYAL", r(O + "loyal.rgb"), 256, 256, "LOYAL", "exact", "LOYAL", H + "build.py")
B = r(O + "bring.rgb"); k = np.arange(len(B)) * 2; k = k[k < 147 * 147]; g = np.full((147 * 147, 3), np.nan, np.float32); g[k] = B[:len(k)]; add("BRING", g, 147, 147, "BRING", "likely", "BRING", "analysis/second-pages/bring.py", "every second pixel lost")
for n, w, h in (("PORT", 332, 332), ("RUN", 449, 449), ("NODE", 699, 299), ("CFO", 365, 271), ("GEN", 240, 208), ("COEF", 83, 76)): add(n, first(yuv(n.lower()), 25, w * h if n != "COEF" else None), w, h, n, "exact" if n != "COEF" else "width only", n, sp)
add("FORM", r(*[O + f"form-{i}.rgb" for i in range(3)]), 1664, 205, "FORM", "width only", "FORM 0 to 2", sp)
def colours(p):
    "middle colour of each frame, as analysis/twitter-pages/later.py does it"
    n = 7500; q = subprocess.run(["nice", "ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", p, "-map", "0:v:0", "-fps_mode", "passthrough", "-vf", "crop=50:50", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.median(np.frombuffer(q, np.uint8).reshape(-1, 2500, 3), 1).astype(np.float32)
SAVED = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/"; keep = lambda c: c[[not (j and j % 6 == 4) for j in range(len(c))]]
V = [keep(colours(SAVED + f"FMI series/♐FMI {i}.mp4")) for i in range(16)]; print("FMI", [len(v) for v in V])
add("FMI", np.concatenate(V[:14] + [V[15], V[14]]), 78, 92, "FMI", "exact", "FMI 0 to 15", tw, "FMI 15 before FMI 14"); add("REVI", keep(colours(SAVED + "♐REVI.mp4")), 32, 32, "REVI", "exact", "REVI", tw)
add("STRAND", png("analysis/twitter-pages/strand-599-repeats-out.png"), 599, 499, "STRAND", "likely", "STRAND, extra's picture", tw, "lower half may have another width")
add("SECOND", png(D + "SECOND.composite.reduced.jpg"), 500, 387, "SECOND", "reduced copy", "SECOND, extra's reduced picture", H + "build.py", "true width 3598")
for n, w, h in (("CAB", 32, 32), ("LEE", 128, 128), ("EL", 70, 70), ("RIA", 25, 25)): add(n, clips(n, w, h), w, h, n, "exact" if n == "CAB" else "likely", n + ", clips held", tw, "clips held only")
add("MUL", np.load("analysis/cab-mul/data/N.npy"), 64, 64, "MUL", "exact", "MUL, orange layer removed", "analysis/cab-mul/7a_difference_blend.py")
add("DELOCK still", png("analysis/widths-and-delock/pictures/delock-still-lines-filled.png")[4::8, 4::8], 100, 100, "DELOCK", "exact", "DELOCK, the picture under the grid", "analysis/widths-and-delock/delock_picture.py", "places under the lines are filled in")
for n, w in (("brother", 100), ("rate", 128), ("belt", 365)): add("SN " + n.upper(), png(f"analysis/sn-bars/pictures/{n}-colour-filled.png"), w, w, "SN " + n.upper(), "exact", "Stabilitory Newing " + n.upper(), "analysis/sn-bars", "much of the colour is estimated")
for n, w in (("4", 68), ("5", 70), ("7b", 78), ("9", 64), ("15", 15)): a = r(C + f"clips/season-{n}.rgb"); add("Season " + n, a, w, -(-len(a) // w), "Season " + n, "rough", "original series", H + "build.py", "missing videos not allowed for")
z = np.load("analysis/layout/tab.npz")
for n in (16, 17):
    a = z["rgb"][z["season"] == n].astype(np.float32); g = np.load(f"analysis/layout/npz/s{n}_W100.npz")["g"]; at = np.arange(len(a)) + g; h = int(at.max()) // 100 + 1; q = np.full((h * 100, 3), np.nan, np.float32); q[at] = a; add(f"Season {n}", q, 100, h, f"Season {n}", "rough", "original series", "analysis/layout", "estimated gaps left empty")
np.savez_compressed(H + "set.npz", **P)
with open(H + "set.tsv", "w") as f: w = csv.writer(f, delimiter="\t"); w.writerow("name width height video size_is shown step source script note".split()); w.writerows(T)
print(len(P), "pictures")
