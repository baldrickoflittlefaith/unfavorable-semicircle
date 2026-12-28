"""Test 1c of CHECKS.txt: the main sample in every soundtrack of up to 20 minutes.   python -B main.py FOLDER 0; ... 1 (two halves)   -> main-0.tsv, main-1.tsv (soundtrack, side, direction, start, speed, likeness: the best place); then main_judge.py"""
import sys, time; import lib as L; L.SR = 3200; from lib import *; import scipy.signal as ss
HALF = sys.argv[2]; z = np.load(Path(sys.argv[1]) / "dict.npz"); ref = ss.resample_poly(z["r00"], 2, 5).astype("f4"); S = speeds(.9); f = open(D / ("main-%s.tsv" % HALF), "w"); print("soundtrack", "side", "direction", "start", "speed", "likeness", sep="\t", file=f); rows = []; t0 = time.time(); h = 0; n = 0
for l in [l for l in (l.rstrip("\n").split("\t") for l in open(P / "analysis/side-difference/list.tsv")) if 10 <= float(l[1]) <= 1200][int(HALF)::2]:
    x = dec(P / l[4], L.SR, int(l[2]))
    if len(x) == 2 and (x[0] - x[1]).std() <= 1e-3 * max(1e-9, x.std()): x = x[:1]
    for c in range(len(x)):
        if x.shape[1] < 3200 or x[c].std() < 1e-4: continue
        y = ready(x[c]); y = np.pad(y, (0, max(0, 14000 - len(y)))); h += x.shape[1] / 3200 / 3600
        for b in (0, 1): o = search(y, [ref], S, .5, bool(b))[0]; r = o[o[:, 2].argmax()]; rows.append((l[4], "LR"[c], b, *r)); print(l[4].split("/")[-1][:40], "LR"[c], "backwards" if b else "forwards", "%.2f" % r[0], "%.4f" % r[1], "%.3f" % r[2], sep="\t", file=f)
    n += 1
    if n % 25 == 0: f.flush(); print(n, "%.1f h" % h, "%.0f s" % (time.time() - t0), flush=True)
f.close(); print("done", n, "%.2f h of sides" % h)
