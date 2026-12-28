"""Every picture searched for drawn letters: name -> (height x width x 3, NaN = never shown; family). Run from the project folder. Writes WORK/pictures.npz.
   nice PY -B analysis/drawn-letters/pictures.py WORK HELD      (HELD = scratch folder of analysis/held-pictures: cells.npz, phase.npz, one.npz)"""
import glob, subprocess, sys, numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
W, HELD = sys.argv[1:3]; sys.path.insert(0, "analysis/jalvinsach-whole")
Z = np.load("analysis/shared-sources/set.npz"); P = {}; O = "viewer/composites/one-offs/"
def add(n, a, fam): a = np.asarray(a, np.float32).copy(); a[a < 0] = np.nan if np.nanmin(a) >= -1 else 0; P[n] = (a, fam)
png = lambda p: np.asarray(Image.open(p).convert("RGB"))
fam = {"LOCK": "lock", "RELOCK": "lock", "BRILL": "brill", "BRILL 49999": "brill", "BRINE": "brill", "NIL": "brill", "DEPTH": "harvest", "DELOCK still": "delock", "SN BROTHER": "sn", "SN RATE": "sn", "SN BELT": "sn"}
for k in Z.files:
    if k.startswith(("Season", "SECOND", "STRAND", "GOLDEN", "HARVEST", "JALV", "DELOCK")): continue
    add(k, Z[k], fam.get(k, k.split()[0].lower()))
# GOLDEN: the copy of 2022 whole; panels and woven halves from it (rows and columns as in shared-sources/build.py); and the video's own frames whole
G = png("sources/community-wiki/docs/june_22_GOLDEN_version.png"); add("GOLDEN, 2022 copy", G, "golden"); add("GOLDEN, video", np.fromfile(O + "golden.rgb", np.uint8).reshape(769, 769, 3), "golden")
for k, (y0, y1, x0, x1) in {"top left": (0, 376, 0, 384), "top right": (0, 376, 386, 769), "bottom left": (386, 674, 0, 384), "bottom right": (386, 674, 386, 769), "strip": (676, 769, 0, 769)}.items():
    a = G[y0:y1, x0:x1].astype(np.float32); g = np.zeros(a.shape[:2], bool); g[(1 - y0) % 2::2, (1 - x0) % 2::2] = 1; b = a.copy(); b[g] = np.nan
    add(f"GOLDEN {k}, first", b, "golden"); add(f"GOLDEN {k}, second", a[(1 - y0) % 2::2, (1 - x0) % 2::2], "golden")
import common as C
H = C.HV; add("HARVEST", H, "harvest"); add("HARVEST top left, second", H[3:320:2, 1:372:2], "harvest")
q = H.astype(np.float32).copy(); g = np.zeros((700, 700), bool); g[3:320:2, 1:372:2] = 1; q[g] = np.nan; add("HARVEST top left, first", q[2:320, :372], "harvest")
add("HARVEST top right", H[2:323, 376:700], "harvest"); add("HARVEST bottom", H[328:627], "harvest")
J = C.J; s = np.load("analysis/jalvinsach-whole/shifts.npz")["s"]; K = J.astype(np.float32).copy(); K[:, C.GRID] = np.nan; K[:, C.LINES] = np.nan
add("JALVINSACH, as posted", J, "jalvinsach"); add("JALVINSACH, rows moved back", np.stack([np.roll(x, -k, 0) for x, k in zip(K[1:], s)]), "jalvinsach")
d = np.load("analysis/jalvinsach-whole/put_back.npy"); add("JALVINSACH, rows moved back by content", np.stack([np.roll(x, -k, 0) for x, k in zip(K[1:], d)]), "jalvinsach")
S2 = png("analysis/mnat-repo/first/second-2999.webp").astype(np.float32); m = (np.abs(S2 - 60).max(2) < 3); k = np.ones(121) / 121; run = np.apply_along_axis(lambda r: np.convolve(r, k, "same"), 1, m.astype(np.float32)) > .97; S2[m & run] = np.nan; add("SECOND", S2, "second")
t = png("analysis/twitter-pages/strand-599-repeats-out.png"); add("STRAND 0 to 99", t[:300], "strand")
c = np.load(HELD + "/cells.npz"); a = (c["cells"] + c["cells2"]) / 2; a = np.clip((a - np.nanmin(a)) * 2, 0, 255); a[c["cnt"] == 0] = np.nan; add("DELOCK, cells under the grid", a[25:95, 39:125], "delock")
o = np.load(HELD + "/one.npz"); a = o["P"] / o["P"][o["ok"]].mean(0) + o["P2"] / o["P2"][o["ok"]].mean(0); a = np.clip(a * 55, 0, 255); a[~o["ok"]] = np.nan; add("DELOCK, one square a cell", a, "delock"); add("DELOCK still", Z["DELOCK still"], "delock")
def gray(x): x = (x - x.min()) / (x.max() - x.min()) * 255; return np.repeat(x[..., None], 3, 2)
p = np.load(HELD + "/phase.npz"); add("LANYARD, average", gray(p["P"].mean(0)), "lanyard")
for i in range(10): add(f"LANYARD, tenth {i} of the rhythm", gray(p["P"][p["bins"] == i].mean(0)), "lanyard")
v = glob.glob("one-offs/second-channel/*UPRIGHT*.webm")[0]; b = subprocess.run(["nice", "ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", v, "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE).stdout
w = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width", "-of", "csv=p=0", v], capture_output=True, text=True).stdout.strip().strip(",")); f = np.frombuffer(b, np.uint8).reshape(-1, w, w, 3).astype(np.float32); print("UPRIGHT", f.shape)
for i in (0, 20, 60, 100, 170, 200, 240, 280, 320): add(f"UPRIGHT, frame {i}", f[i], "delock")
add("UPRIGHT, frames 166 to 235", f[166:236].mean(0), "delock")
D = np.concatenate([np.fromfile(f"viewer/composites/series/dual-{i}.rgb", np.uint8).reshape(-1, 3) for i in range(10)])[1::2][:591361]; add("DUAL, flat", D.reshape(769, 769, 3), "dual")
for n, (i, j) in {"red across, green up": (0, 1), "red across, blue up": (0, 2), "green across, blue up": (1, 2)}.items():
    h = np.zeros((256, 256)); np.add.at(h, (255 - D[:, j].astype(int), D[:, i].astype(int)), 1); add("DUAL, points, " + n, np.repeat(np.minimum(np.log1p(h) * 40, 255)[..., None], 3, 2), "dual")
for n in ("4", "5", "6", "7b", "16", "17"): add(f"Season {n}, straightened", png(f"analysis/straighten2/season-{n}-averaged.png")[3::6, 3::6], "season" + n)
for n, w in (("april-10", 0),): pass
np.savez(W + "/pictures.npz", **{f"{n}|{fm}": a for n, (a, fm) in P.items()})
for n, (a, fm) in P.items(): print(f"{n:45s} {a.shape[1]:5d} x {a.shape[0]:5d}  shown {np.isfinite(a[..., 0]).mean():.3f}  levels {np.nanmin(a):.0f} to {np.nanmax(a):.0f}  family {fm}")
