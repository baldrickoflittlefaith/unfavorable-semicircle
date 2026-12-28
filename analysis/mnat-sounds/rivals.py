"""Claim A, the rivals: best score of other music with its tuning fitted. Usage: python -B rivals.py WORK NAME ... (two halves: see run.sh)"""
import sys, numpy as np
import search as s
W = sys.argv[1]; s.HOP = .2
for k in sys.argv[2:]:
    x = s.rd(f"{W}/{k}.wav" if k in ("redloc", "retio", "loyal") else f"{W}/other/{k}.wav"); row = []; n = 0
    for b in (0, -814):
        m = np.zeros(3)
        for c in range(-100, 101, 25): t = s.table(s.speed(x[:int(60 * s.SR * (1 if b == 0 else .625))], b + c))[0]; n += len(t); m = np.maximum(m, [s.score(t, cl).max() for cl in s.C])
        row.append(m)
    print(f"{k:7s} own speed", " ".join("%.3f" % v for v in row[0]), "| slowed 1.6 times", " ".join("%.3f" % v for v in row[1]), "| windows", n, flush=True)
if "redloc" in sys.argv:
    T, at = s.table(s.speed(s.rd(W + "/redloc.wav"), 1200 * np.log2(1.52))); mid = np.array([a[0] for a in at]); print("REDLOC at 1.52 times its speed (same recording as DELOCK):", ", ".join(f"{sc.max():.3f} at {mid[sc.argmax()]:.2f} s" for sc in (s.score(T, c) for c in s.C)), flush=True)
