"""All pictures of the search -> WORK/pics/NAME.npy.  PY -B analysis/verdana-search/pictures.py OLD   (OLD = pictures.npz as written by analysis/drawn-letters/pictures.py)"""
import sys, os, glob, subprocess, numpy as np
from PIL import Image
sys.path.insert(0, "analysis/leaning"); from fix import load
W = os.environ["WORK"] + "/pics/"; os.makedirs(W, exist_ok=True); S = "viewer/composites/series/"; O = "viewer/composites/one-offs/"; out = []
def add(n, a, g):
    a = np.asarray(a, np.float32).copy()
    if a.ndim == 2: a = np.repeat(a[..., None], 3, 2)
    a[a < 0] = np.nan; np.save(W + n.replace("/", "-") + ".npy", a); f = np.isfinite(a[..., 0]).mean(); out.append((n, g, a.shape[1], a.shape[0], f)); print(f"{n}\t{g}\t{a.shape[1]}\t{a.shape[0]}\t{f:.3f}", flush=True)
rgb = lambda *p: np.concatenate([np.fromfile(q, np.uint8).reshape(-1, 3) for q in p]); png = lambda p: np.asarray(Image.open(p).convert("RGB"))
def flat(x, w): h = -(-len(x) // w); q = np.full((h * w, 3), np.nan, np.float32); q[:len(x)] = x; return q.reshape(h, w, 3)
P = np.load(sys.argv[1]); fix = load(); disputed = {"PORT", "RUN", "NODE", "CFO", "GEN", "COEF", "FORM", "LOYAL"}
for k in P.files:
    n, fam = k.split("|")
    if n.startswith(("UPRIGHT, frame ", "Season")) or n == "DUAL, flat": continue
    a = fix[n] if n in ("BROTHER", "CLEAN") else P[k]; add(n, a, "disputed" if n in disputed else "newing" if n.startswith("SN ") else "clips laid out" if n in ("DELOCK still", "LANYARD, average") or n.startswith("LANYARD") else "flat")
Z = np.load("analysis/shared-sources/set.npz")
for k in Z.files:
    if k.startswith(("STRAND", "JALV")) or k == "DEPTH": add("shared, " + k, Z[k], "flat")
C = "stabilitory-newing-composites/"
for n in ("brother-all-50-columns", "belt-all-50-columns", "rate-all-50-columns"): add("SN " + n, png(C + n + ".png"), "newing")
add("BREADTH, flat", png("analysis/breadth-flat/breadth-flat.png"), "3D"); add("BREADTH, flat, contrast raised", png("analysis/breadth-flat/breadth-flat-stretched.png"), "3D")
D = rgb(*[S + f"dual-{i}.rgb" for i in range(10)])[1::2][:591361]; add("DUAL, flat", D.reshape(769, 769, 3), "3D"); add("DUAL, flat, every third from " + "0", D[::3][:443 * 444].reshape(444, 443, 3), "3D")
c = rgb(O + "cullet.rgb"); c = c[np.arange(len(c)) % 6 != 5]; add("CULLET, 960 wide", flat(c, 960), "3D"); add("CULLET, 722 wide", flat(rgb(O + "cullet.rgb"), 722), "3D")
add("DIAGONAL, 210 wide", flat(rgb(O + "diagonal.rgb"), 210), "3D"); add("STEM, 1000 wide", flat(rgb(O + "stem.rgb"), 1000), "3D")
f = rgb(*[S + f"fend-{i}.rgb" for i in range(20)])
for w in (297, 100, 1000): add(f"FEND, {w} wide", flat(f[:88209] if w == 297 else f[:30000] if w == 100 else f, w), "3D")
m = rgb(S + "moth-0.rgb"); add("MOTH 0, 1000 wide", flat(m, 1000), "3D"); add("MOTH 0, 99 wide", flat(m[:9801 * 4], 99), "3D"); add("MOTH 0, 297 wide", flat(m[:9801 * 12], 297), "3D")
for i in (0, 8): l = rgb(S + f"locus-{i}.rgb"); add(f"LOCUS {i}, 887 wide", flat(l, 887), "3D"); 
add("ROOT, 887 wide", flat(rgb(O + "root.rgb"), 887), "disputed")
s = rgb(*[S + f"slim-{i}.rgb" for i in range(4)]); add("SLIM, 294 wide", flat(s, 294), "3D"); add("SLIM, 1413 wide", flat(s, 1413), "3D"); add("POINT, 506 wide", flat(rgb("viewer/composites/columns/point.rgb") if os.path.exists("viewer/composites/columns/point.rgb") else rgb("viewer/composites/clips/point.rgb"), 506), "3D")
for n, w in (("holdout", 377), ("max-tend", 204), ("retio", 78), ("crem", 53), ("crimp", 52), ("wingset", 65), ("lone", 49), ("n-brill", 791), ("redloc", 90), ("or-110001", 995), ("fold", 33), ("reset-strange-yd", 377)): add(f"{n.upper()}, square", flat(rgb(O + n + ".rgb"), w), "one-off laid square")
open("analysis/verdana-search/pictures.tsv", "w").write("picture\tgroup\tcolumns\trows\tshown\n" + "".join("%s\t%s\t%d\t%d\t%.3f\n" % q for q in out)); print(len(out), "pictures,", sum(q[2] * q[3] for q in out) / 1e6, "million pixels")
