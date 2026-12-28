"""control_marks.py : counts the controls that pass M1 (swing >= .03, ratio >= 5), and whether the rate is the true one (within 0.15%)."""
import pickle, sys, numpy as np
from lib import W
out = pickle.load(open(f"{W}/controls.pkl", "rb")); C = {"rec11": 11025/44100, "rec8": 8000/44100}
rows = [(t, k+(" smooth" if k in ("file", "bytes") and h == "smooth" else ""), nm, st, d, r*C.get(k, 1), g, a, q, z, e) for t, k, nm, st, d, h, r, g, a, q, z, m, e in out]
ok = lambda x: x[7] >= .03 and x[8] >= 5; true = lambda x: abs(x[6]/x[5]-1) < max(.0015, .0)
for t in ("belt", "brother"):
    print(f"== compressed as {t}: passing with the true rate / passing with another rate / number")
    R = [x for x in rows if x[0] == t]
    for k in ("bytes", "bytes smooth", "file", "file smooth", "tape", "rec44", "rec11", "rec8"):
        K = [x for x in R if x[1] == k]; print(f" {k}: all {sum(ok(x) and true(x) for x in K)} / {sum(ok(x) and not true(x) for x in K)} / {len(K)}")
        for lab, i in (("semitones", 3), ("length", 4)) + ((("sound", 2),) if " " not in k else ()):
            print("    by", lab, " ".join(f"{v}: {sum(ok(x) and true(x) for x in K if x[i] == v)}/{sum(ok(x) and not true(x) for x in K if x[i] == v)}/{sum(x[i] == v for x in K)}" for v in sorted({x[i] for x in K})))
print("== records of 8 among those that pass with the true rate: chance of the lines at eighths, log10; and the best of periods 7, 9, 11, 13")
for t in ("belt", "brother"):
    for k in ("bytes", "file", "rec44", "rec11", "rec8"):
        K = [x for x in rows if x[0] == t and x[1] == k and ok(x) and true(x)]
        if K: a = np.array([x[10][0][2] for x in K]); b = np.array([x[10][1] for x in K]); print(t, k, len(K), "under -4:", int((a < -4).sum()), "under -6:", int((a < -6).sum()), "lowest %.1f" % a.min(), "| other periods under -4:", int((b < -4).sum()), "lowest %.1f" % b.min())
