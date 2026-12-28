"""Rival texts, the lead's text, quieter controls, and exact values at the irregular places.   PYTHON -B rivals.py VIDEO EMPTYFOLDER"""
import sys; sys.dont_write_bytecode = True
import numpy as np, layouts
from hidden import *
import subprocess
d = np.load(S+"/study.npz"); s = str(d["s"]); known = d["known"]; n = len(known); sx = s.replace("?", "x"); v = moments(d["x"], n)
f = np.load(S+"/fit.npz"); c0 = align(f["v"], f["off"], trace=False)[0]; r1 = np.random.default_rng(3); C = []
for _ in range(200):
    u = "".join(r1.permutation(list(UNIT))); off = np.full(n, .1)
    for _ in range(2): c, p = align(f["v"], off, u); t = text_of(p, u); r = f["v"]-predict(t); ok = np.abs(r-off) < 1.2; off = layouts.q.np.where(ok.any(), np.median(r[ok]), .1)*np.ones(n)
    C.append((c, u))
C.sort(); off = np.full(n, .1)
print(f"F. cost of 'Estab Discon' {c0:.0f}; 200 random orders of its letters: least", [(round(float(a)), b) for a, b in C[:3]], "middle", round(float(C[100][0])))
# the lead's text: what stands before each seen character there
LEAD = {"t": "x", "D": "a", "o": "i", "E": "n", "b": "s", "\r": "c", "a": "t", "i": "D", "n": "o", " ": "b", "c": "s", "\n": "\r"}
see, be, af, D, k = setup(sx, known, v); odd = np.array([s[4*j+3] in "tDoEb\r" or (s[4*j+3] == "s" and s[4*j+2] == "i") for j in range(n)])
bl = np.array([ord(LEAD[s[4*j+3]]) if s[4*j+3] in LEAD else (32 if odd[j] else ord("E")) for j in range(n)])/256; nt = known & np.array([c != "t" for c in s[3::4]])
def two(b1, b2, w):
    A = np.c_[b1, b2, see/100, D]; y = v-see; b, r, sd = robust(A, y, w*1.); q_ = []
    for _ in range(300): m = np.bincount(rng.integers(0, k.max()+1, k.max()+1), minlength=k.max()+1)[k]; q_.append(robust(A, y, w*m*1., 4)[0][:2])
    return b[:2], np.std(q_, 0)
b, e = two(be, bl, nt); print(f"Both texts at once, low byte first: weight of 'Estab Discon' {b[0]:.2f} +- {e[0]:.2f}, of the lead's 'taDionEsb sc' {b[1]:.2f} +- {e[1]:.2f}")
# quieter controls
src = layouts.subprocess.run
def loud(a, **k_): return src([("256k" if z == "124k" else z) for z in a], **k_)
for lay in ("LE", "BE", "8"):
    layouts.subprocess.run = loud; z = layouts.played(np.nan_to_num(predict(sx, lay), nan=60), "q"+lay); layouts.subprocess.run = src
    w = moments(q.hold_tops(q.undo_filter(z), .96)[0], n); b, e, sd, nk = pq(sx, known, w); print(f"OURS {lay}, 256 kbit/s: p = {b[0]:.2f} +- {e[0]:.2f}, q = {b[1]:.2f} +- {e[1]:.2f}, typical miss {sd:.2f}")
A = np.c_[be, af, see/100, D]; b, r, sd = robust(np.c_[be, see/100, D], v-see, known*1.); val = v-np.c_[see/100, D]@b[1:]; np.save(S+"/val.npy", val)
r = val-see-be; print("miss of known values: over 0.5:", round(np.mean(np.abs(r[known]) > .5), 3), "over 1:", round(np.mean(np.abs(r[known]) > 1), 3), "worst", np.abs(r[known]).max().round(2))
for a, b_ in ((0, 24), (44, 82), (184, 212), (376, 412), (590, 625), (715, 730), (1010, 1038)): print(a, " ".join(f"{z:.2f}" for z in val[a:b_]))
