"""Test 1b of CHECKS.txt: single samples of RATE in the soundtracks of BROTHER and BELT.   python -B elsewhere.py FOLDER   -> elsewhere.tsv (kind, soundtrack, side, sample, direction, start, speed, semitones, likeness)"""
import sys, csv, collections, time; import lib as L; L.SR = 3200; from lib import *; import scipy.signal as ss
W = Path(sys.argv[1]); z = np.load(W / "dict.npz"); C = collections.Counter((r["part"], r["beat"], r["sample"]) for r in csv.DictReader(open(D / "notes.tsv"), delimiter="\t")); C = collections.Counter(k[2] for k in C); use = [k for k, _ in C.most_common(6)]; print("samples", use, flush=True); refs = [ss.resample_poly(z["r" + k[1:]], 2, 5).astype("f4") for k in use]
SD = [l.rstrip("\n").split("\t") for l in open(P / "analysis/side-difference/list.tsv")]; own = [l for l in SD if "stabilitory-newing-B" in l[4]]; oth = [l for l in SD if 180 <= float(l[1]) <= 1200 and "stabilitory" not in l[4]]; rg = np.random.default_rng(4); pick = []
for i in rg.permutation(len(oth)):
    if len(pick) == 10: break
    x = dec(P / oth[i][4], L.SR, int(oth[i][2]), 0, 370)
    if (np.abs(x[0]) > 1e-3).mean() > .5: pick.append(oth[i])
S = speeds(.9); f = open(D / "elsewhere.tsv", "w"); print("kind", "soundtrack", "side", "sample", "direction", "start", "speed", "semitones", "likeness", sep="\t", file=f); t0 = time.time()
for kind, l in [("channel", l) for l in own] + [("other", l) for l in pick]:
    x = dec(P / l[4], L.SR, int(l[2]), 0, 370)
    for c in range(len(x) if kind == "channel" else 1):
        if x[c].std() < 1e-4: continue
        y = ready(x[c])
        for back in (0, 1):
            for k, o in zip(use, search(y, refs, S, .5, bool(back))):
                for r in o[np.argsort(-o[:, 2])][:40]: print(kind, l[4].split("/")[-1][:34], "LR"[c], k, "backwards" if back else "forwards", "%.3f" % r[0], "%.5f" % r[1], "%.3f" % (12 * np.log2(r[1])), "%.3f" % r[2], sep="\t", file=f)
    f.flush(); print("%.0f s" % (time.time() - t0), l[4].split("/")[-1][:34], flush=True)
