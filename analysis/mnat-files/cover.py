"""Descriptive, no mark: which seconds of the right side follow jfxwebkit.dll, and which bytes. usage: PYTHON -B cover.py a.f32 FILE"""
import numpy as np, decide
from decide import read, B
C = [(1, 16362787), (1, 15963296), (-1, 22319226), (-1, 21798321), (-1, 20521515), (-1, 22377975), (-1, 25518723)]; M = 5000; got = {}
def like(x, p):
    if p < 0 or p + M + 1 > len(B): return 0.
    d = np.diff(B[p:p + M + 1]); return float(d @ x / np.sqrt((x @ x) * max(d @ d, M * 100.0)))
for t in range(0, 1322):
    X = {ph: read(1, t, 5000, sec=1.0, phase=ph)[:M] for ph in (0, .5)}; r = []
    for d, c in C:
        p = c + 5000 * t if d > 0 else c - 5000 * (t + 1); r.append(max((like(X[ph][::d] * d, p) - max(like(X[ph][::d] * d, p + 7), like(X[ph][::d] * d, p - 7), 0), like(X[ph][::d] * d, p), p) for ph in X))
    k = int(np.argmax([q[1] for q in r]))
    if r[k][1] > .08 and r[k][0] > .04: got[t] = (k, r[k][2], r[k][1])
runs = []
for t in sorted(got):
    if runs and runs[-1][0] == got[t][0] and t - runs[-1][2] <= 8: runs[-1][2] = t; runs[-1][3].append(t)
    else: runs.append([got[t][0], t, t, [t]])
S = np.zeros(len(B), bool); print("line, from, to, seconds that agree, bytes")
for k, a, b, s in runs:
    if len(s) < 3: continue
    d, c = C[k]; lo, hi = (c + 5000 * a, c + 5000 * (b + 1)) if d > 0 else (c - 5000 * (b + 1), c - 5000 * a); S[max(lo, 0):hi] = True; print(f"  {'forwards ' if d > 0 else 'backwards'} {c}  {a // 60}:{a % 60:02d} to {(b + 1) // 60}:{(b + 1) % 60:02d}  {len(s)} of {b + 1 - a} s   bytes {lo} to {hi}")
i = np.flatnonzero(S); print("bytes heard at least once:", int(S.sum()), "between", int(i[0]), "and", int(i[-1]) + 1, "| seconds inside these runs:", sum(b + 1 - a for k, a, b, s in runs if len(s) >= 3), "of 1324")
