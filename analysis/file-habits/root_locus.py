"""root_locus.py: is ROOT made from LOCUS 12? -> root_locus.txt
1 a table from LOCUS 12's colour to ROOT's, learnt on odd stretches of 6,000 frames and tried on even ones, against every other LOCUS and LOCUS 12 shifted
2 steps in step, by place in six: at place 4 the picture does not change in LOCUS, so what moves there is mostly YouTube's own noise. If ROOT follows it, ROOT
  was made from a copy that had been through YouTube; if not, from the maker's file or from a different YouTube copy
3 the sounds: loudness second by second, and the waveforms. Run: nice python3 -I analysis/file-habits/root_locus.py"""
import subprocess, glob
import numpy as np
C = "viewer/composites/"; out = open("analysis/file-habits/root_locus.txt", "w")
def say(*a): print(*a); print(*a, file=out, flush=True)
def load(p): return np.fromfile(p, np.uint8).reshape(-1, 3).astype(np.float32)
R = load(C + "one-offs/root.rgb"); n = len(R); black = R.max(1) < 40; say(n, "frames; black in ROOT", int(black.sum()))
seg = np.arange(n) // 6000 % 2 == 1
def fit(L, name):
    q = (L // 6).astype(int); key = q[:, 0] * 1849 + q[:, 1] * 43 + q[:, 2]; g = ~black; T = np.zeros((43 ** 3, 3)); c = np.bincount(key[g & seg], minlength=43 ** 3)
    for k in range(3): T[:, k] = np.bincount(key[g & seg], R[g & seg, k], 43 ** 3) / np.maximum(c, 1)
    t = g & ~seg & (c[key] >= 5); e = R[t] - T[key[t]]; v = R[t] - R[t].mean(0); say(f"{name}: share of ROOT's colour explained {1 - (e ** 2).sum() / (v ** 2).sum():.3f} on {t.mean() * 2:.0%} of the tested frames")
Ls = {j: load(f"{C}series/locus-{j}.rgb") for j in range(16) if glob.glob(f"{C}series/locus-{j}.rgb")}
for j in Ls: fit(Ls[j], f"LOCUS {j}")
A = Ls[12]
for s in (1, 6, 600, 60000): fit(np.roll(A, s, 0), f"LOCUS 12 moved {s}")
r = np.diff(R, axis=0); a = np.diff(A, axis=0); ok = ~(black[1:] | black[:-1]); k = np.arange(1, n) % 6; g = r.sum(1); h = a.sum(1); ok &= (np.abs(r).max(1) < 40) & (np.abs(a).max(1) < 40)
X = np.c_[a, np.ones(len(a))]; B = np.linalg.lstsq(X[ok], r[ok], rcond=None)[0]; p = X @ B
for c in range(6):
    m = ok & (k == c); say(f"place {c}: steps in step {np.corrcoef(p[m].ravel(), r[m].ravel())[0, 1]:.3f} | mean size LOCUS {np.abs(a[m]).sum(1).mean():.2f}, ROOT {np.abs(r[m]).sum(1).mean():.2f}")
z = A[black].mean(0); say("mean LOCUS 12 colour where ROOT is black", z.round(1), "elsewhere", A[~black].mean(0).round(1))
say("\nblack frames shared")
rb = black
for j in Ls:
    lb = Ls[j].max(1) < 20; say(f"LOCUS {j}: {lb.sum()} black, shared with ROOT {(lb & rb).sum()}, luck {lb.sum() * rb.sum() / n:.0f}")
say("\nplace 4 again, away from black frames, once the steps just before and after are allowed for (11 steps of LOCUS 12, all colours)")
near = np.convolve(black.astype(int), np.ones(41), "same")[1:] > 0; w = 5
def partial(c, src):
    b = np.diff(Ls[src], axis=0); i = np.where((k == c) & ~near)[0]; i = i[(i > 20) & (i < n - 30)]; i = i[(np.abs(b[i]).max(1) < 12) & (np.abs(r[i]).max(1) < 12)]
    O = np.concatenate([b[i + d] for d in range(-w, w + 1) if d], 1); O = np.c_[O, np.ones(len(i))]; h = len(i) // 2
    y = r[i]; base = np.linalg.lstsq(O[:h], y[:h], rcond=None)[0]; e = y[h:] - O[h:] @ base; Q = np.c_[O, b[i]]; full = np.linalg.lstsq(Q[:h], y[:h], rcond=None)[0]; f = y[h:] - Q[h:] @ full
    return len(i), 1 - (e ** 2).sum() / (y[h:] ** 2).sum(), 1 - (f ** 2).sum() / (y[h:] ** 2).sum()
for src in (12, 10, 0):
    for c in range(6): say(f"LOCUS {src} place {c}: %d steps; ROOT's step explained by the neighbours {100 * (z := partial(c, src))[1]:.1f}%%, with the step itself {100 * z[2]:.1f}%%" % partial(c, src)[0])
for v in ("series/locus-12", "series/dual-0", "one-offs/root"):
    x = load(C + v + ".rgb"); d = np.abs(np.diff(x, axis=0)).max(1); kk = np.arange(1, len(x)) % 6; say(v, "share of steps that are exactly nothing, by place", [round(float((d[kk == c] == 0).mean()), 3) for c in range(6)])
