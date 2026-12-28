"""rows2_draw.py SCANDIR OUTDIR: draws every lasting distance over 200 samples of the second search (3 stretches or more), except +BROTHER's repeated notes.   python -B rows2_draw.py SCANDIR OUTDIR > rows2_draw.txt
Besides the drawing: "standing" = share of the drawing's variation that stays the same in all rows (upright stripes, as in a table); "changing" = likeness of rows next to each other, and 20 rows apart, after that is taken away."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, glob, collections, subprocess, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scan18 as s
from PIL import Image, ImageDraw
from scipy.ndimage import uniform_filter1d
T = collections.defaultdict(list); R = s.R
for l in sorted({l for f in glob.glob(sys.argv[1] + "/rows2-*.tsv") for l in open(f)}):
    n, c, t, L, a, *_ = l.split("\t"); T[n, int(c)].append((int(L), int(t), float(a)))
I = dict(s.items()); K = []; done = set()
for (n, c), v in sorted(T.items()):
    G = []
    for z in sorted(v):
        if z[0] < 200 or n.startswith("⊕ BROTHER"): continue
        if G and z[0] - G[-1][-1][0] <= max(1, z[0] / 1000): G[-1].append(z)
        else: G.append([z])
    for g in sorted(G, key=len, reverse=True)[:4]:
        L, t, a = max(g, key=lambda z: z[2]); k = (n, round(np.log(L) * 100))
        if len(g) >= 3 and k not in done: done.add(k); K.append((n, c, t, L, len(g)))
def like(x, L, k): m = int(min(len(x) - k * L - 2, 3 * R)); i = np.arange(m) + k * L; j = i.astype(int); y = x[j] * (1 - (i - j)) + x[j + 1] * (i - j); return float(np.corrcoef(x[:m], y)[0, 1])
tiles = []
for n, c, t, L, g in K:
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t), "-t", "30", "-i", str(I[n]), "-map", "0:a:0", "-ac", "2", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout; x = np.frombuffer(b, "<f4").reshape(-1, 2)[:, c].astype("f8")
    if len(x) < 3 * L: continue
    x = x - uniform_filter1d(x, int(min(4 * L, len(x) / 2))); k = max(1, min(6, int(5 * R / L))); q = max(np.linspace(L - max(1.5, L / 2000), L + max(1.5, L / 2000), 121), key=lambda v: like(x, v, k)); h = min(240, int((len(x) - 1) / q)); P = x[(np.arange(h)[:, None] * q + np.arange(int(q))).astype(int)]; C = P - P.mean(0); st = 1 - C.var() / P.var(); r = lambda d: float(np.corrcoef(C[:-d].ravel(), C[d:].ravel())[0, 1]) if h > d + 5 else float("nan")
    print("%-34s side %d from %5d s: %9.2f samples, %3d stretches, %3d rows drawn; standing %.2f; changing part alike 1 row %.2f, 20 rows %.2f" % (n, c, t, q, g, h, st, r(1), r(20)), flush=True)
    lo, hi = np.percentile(P, (1, 99)); im = Image.fromarray((np.clip((P - lo) / (hi - lo + 1e-9), 0, 1) * 255).astype(np.uint8)).resize((300, 240), Image.BOX); e = Image.new("RGB", (300, 258), (12, 12, 12)); e.paste(im.convert("RGB"), (0, 18)); ImageDraw.Draw(e).text((3, 3), "%s side %d %d s, %.1f" % (n.encode("ascii", "ignore").decode()[:22], c, t, q), fill=(225, 225, 225)); tiles.append(e)
for p in range(0, len(tiles), 30):
    U = tiles[p:p + 30]; S = Image.new("RGB", (6 * 306, (len(U) + 5) // 6 * 264), (12, 12, 12))
    for i, e in enumerate(U): S.paste(e, (i % 6 * 306, i // 6 * 264))
    S.save("%s/rows2-%d.png" % (sys.argv[2], p // 30))
