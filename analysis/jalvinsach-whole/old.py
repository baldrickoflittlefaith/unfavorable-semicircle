"5: older tests again at 1,000 wide.   PY -B analysis/jalvinsach-whole/old.py weave|dither|search|grey PICS.npz [WORK]   (PICS.npz from analysis/speckle/build.py)"
import sys, os, runpy; import numpy as np
from PIL import Image
what, pics = sys.argv[1:3]; W = "analysis/jalvinsach-whole/"; J = np.fromfile("viewer/composites/one-offs/jalvinsach.rgb", np.uint8).reshape(250, 1000, 3)
def put_back():
    e = np.load(W + "shifts.npz")["s"]; r = np.arange(1, 250); return np.stack([np.roll(J[i], -k, 0) for i, k in zip(r, e) if i % 12 != 6 or i < 44])
if what == "weave":
    Z = np.load(pics); w = sys.argv[3] + "/w.npz"; np.savez(w, **{"JALVINSACH": J[4:].astype(np.int16), "JALVINSACH at 500": J.reshape(500, 500, 3)[8:].astype(np.int16), "GOLDEN-2022": Z["GOLDEN-2022"], "HARVEST": Z["HARVEST"], "DEPTH": Z["DEPTH"]}); sys.argv = ["weave.py", w]; runpy.run_path("analysis/weaves/weave.py", run_name="__main__")
if what == "dither":
    sys.path[:0] = ["analysis/dithering"]; sys.argv = sys.argv[:1]; from methods import *
    for n, a in (("whole, 1,000 wide, from row 5", J[4:]), ("rows put back", put_back()[3:]), ("rows put back, right of the streak, columns 420 to 1,000", put_back()[3:, 420:])): report(n, *run(np.ascontiguousarray(a)))
if what == "search":
    sys.path[:0] = ["analysis/woven-sources"]; import common
    old = common.parts
    def parts(Z, closed=False): y = np.ones((246, 1000), bool); return {"JALVINSACH whole": (J[4:].astype(int), y, 4, 0, "JALVINSACH")}
    common.parts = parts; w = sys.argv[3]
    for sc in ("same", "half"): os.makedirs(w, exist_ok=True); sys.argv = ["search.py", pics, w, sc, "0", "1"]; runpy.run_path("analysis/woven-sources/search.py", run_name="__main__"); print("REPORT"); sys.argv = ["report.py", w, sc]; runpy.run_path("analysis/woven-sources/report.py", run_name="__main__")
if what == "grey":
    a = J[4:].astype(int); l = a.max(2) > 40; d = l & (np.ptp(a, 2) <= 12) & (a.min(2) > 12) & (a.max(2) < 243); near = lambda t: ((a <= t) | (a >= 255 - t)).sum(2); r = np.arange(4, 250)[:, None] + 1; c = np.arange(1000)[None] + 1
    full = l & (a.min(2) >= 243); lines = np.isin(c, [172, 298, 356, 601, 671, 871, 941, 17, 149, 466]); gr = (r % 12 == 7); gc = (c % 12 == 7); one = np.ones_like(l)
    for n, q in (("dim or middling grey dots (the 'diagonal')", d), ("white dots", full), ("all other lit dots", l & ~d & ~full)): print(f"{n}: {q.sum()}; in the grid's rows {(q & gr).sum()/q.sum():.2f} (area {(gr*one).mean():.2f}), in the ten grey upright lines {(q & lines).sum()/q.sum():.2f} (area {(lines*one).mean():.3f}), in the grid's columns {(q & gc).sum()/q.sum():.2f} (area {(gc*one).mean():.2f}), left half {q[:, :500].sum()/q.sum():.2f}")
