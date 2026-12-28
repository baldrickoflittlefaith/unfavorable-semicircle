"""L8: do the frames of BRILL's missing numbers stand in any saved video under another number?  PYTHON -B analysis/lost-frames/gaps.py > analysis/lost-frames/gaps.txt   (after harvest.py brill)"""
from lib import *
z = np.load(WORK + "brill.npz"); num = z["where"]; P = pattern(np.repeat(z["y"][:, None], 1, 1)); own = {int(n): i for i, n in enumerate(num)}
v = np.concatenate(list(pieces(glob.glob("one-offs/second-channel/*BRILL 49999-D9X9*.webm")[0]))); ln = np.array([int(38 * k / 30 + .35) for k in range(len(v))]); L = pattern(v); at = {int(n): k for k, n in enumerate(ln)}
G = [n for n in range(29274) if n not in own and n in at]; H = [n for n in list(own)[::130] if n in at][:200]
for name, S in (("missing numbers", G), ("held numbers, own video left out", H)):
    a, b = [], []
    for n in S:
        s = P @ L[at[n]]; 
        if n in own: s[own[n]] = -1
        t = L @ L[at[n]]; t[at[n]] = -1; a.append((float(s.max()), n, int(num[s.argmax()]))); b.append((float(t.max()), n, int(ln[t.argmax()])))
    for w, r in (("saved videos", a), ("other frames of the long video", b)): print(f"{len(S)} {name} against {w}: middle of the highest likeness {np.median([x[0] for x in r]):.3f}, highest {max(r)[0]:.3f} ({max(r)[1]} with {max(r)[2]}), 0.5 or more: {[(n, m, round(q, 2)) for q, n, m in r if q >= .5]}")
