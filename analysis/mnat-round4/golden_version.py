"""golden_version.py OUT : does the public version text 10.0.10586.0 stand inside records of GOLDEN's log? The ending "_neutral_neutral_cw5n1h2txyewy" is sought as mnat does (golden_10586.rs, MIT, Copyright (c) 2026 MaheshNat), and only places whose signs 10 and 8 before it are full stops are kept: twelve digits and stops are read there, nothing else is printed. Marks: CHECKS.txt, step 2d"""
import sys, glob, numpy as np; sys.path.insert(0, "../golden-again"); from head import find
u = lambda s: np.array([b for c in s for b in (ord(c), 0)], float); P = u("_neutral_neutral_cw5n1h2txyewy"); V = "10.0.10240.0 10.0.10586.0 10.0.14393.0 10.0.15063.0".split(); W = []; H = []; T = []; al = 0
for f in sorted(glob.glob(sys.argv[1] + "/fit_*.npz")):
    v = np.nan_to_num(np.load(f)["v"], nan=300.)
    if len(v) < 200: continue
    d = np.sqrt(((np.lib.stride_tricks.sliding_window_view(v, len(P)) - P) ** 2).mean(1)); h = [k for k, _ in find(v)]
    for k in np.flatnonzero(d < 8):
        if k < 30 or d[k] > d[max(0, k - 3):k + 4].min(): continue
        al += 1; w = v[k - 24:k:2]
        if abs(w[2] - 45) > 3 or abs(w[4] - 45) > 3: continue
        a = [q for q in h if q <= k]; b = [q for q in h if q > k]; W.append(w); T.append(f[-9:-4]); H.append((k - 24 - a[-1], b[0] - a[-1], abs((b[0] - a[-1] - v[a[-1] + 4] + 128) % 256 - 128) < 4, k + len(P) <= b[0]) if a and b else None)
W = np.array(W); print("places of the ending", al, "| with the two full stops", len(W), "in", len(set(T)), "runs"); m = np.median(W, 0) + 1; print("the twelve signs, middle, plus 1 (letters are read 1 too low):", m.round(1)); print({v: round(float(np.sqrt(np.mean((m - [ord(c) for c in v]) ** 2))), 2) for v in V})
q = [x for x in H if x]; g = [x for x in q if x[2]]; print("with a head before and after:", len(q), "| of these the next head stands where the record's own length (last byte) puts it:", len(g), "| there the version text ends before the end of the record:", sum(x[3] for x in g)); print("distance of the version after the head (known lengths):", sorted(x[0] for x in g)[::max(1, len(g) // 12)], "| lengths of these records:", sorted({int(x[1]) for x in g})[:12])
