"""TEST B. LOOPS=workfolder of analysis/loops PY breaks.py > breaks.tsv (with the word again: HOLDOUT and RESET only, 1,000 sets): do the ends of returning passages lie at equal distances (blocks of 60 to 600 s, 2.5% loose), as the 23 files of HOLDOUT make them do?"""
import sys, os, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, H + "/../loops"]; from segments import runs; from numba import njit
W = os.environ["LOOPS"] + "/"; g = np.random.default_rng(4)
@njit(cache=True)
def best(t, T):
    """highest z of the number of ends in one window; length and phase"""
    n = len(t); z0 = -9.; L0 = p0 = 0.; c0 = 0; L = 60.
    while L <= min(600., T / 5):
        w = max(8., .05 * L); q = w / L
        for i in range(n):
            a = t[i] % L; c = 0
            for j in range(n):
                if (t[j] % L - a) % L <= w: c += 1
            z = (c - 1 - (n - 1) * q) / np.sqrt((n - 1) * q * (1 - q))
            if z > z0: z0, L0, p0, c0 = z, L, a, c
        L += 4 * L / T
    return z0, L0, p0, c0
rows = [l.rstrip("\n").split("\t") for l in open(W + "list.tsv")]; tried = 0
for r in rows:
    f = W + "r/%s.npz" % r[0]; T = float(r[1])
    if T < 300 or 'again' in sys.argv and not ('HOLDOUT' in r[4] or 'RESET' in r[4]) or not os.path.exists(f): continue
    z = np.load(f); E = []
    for q in z.files:
        if q[0] in "RD" or q[-1] == "B": continue
        for o in runs(z, q, T):
            if o[4] >= 5 and q[-1] == "A": E += [o[2], o[3], o[2] + o[1], o[3] + o[1]]
    E = np.sort(np.array([e for e in E if 10 < e < T - 10])); K = []
    for e in E:
        if not K or e - K[-1] > 8.2: K.append(e)
    E = np.array(K); 
    if len(E) < 10: continue
    if len(E) > 400: E = np.sort(g.choice(E, 400, False))
    b = best(E, T); null = []
    for _ in range(1000 if len(E) < 40 or 'again' in sys.argv else 200 if len(E) < 150 else 40): d = np.diff(np.concatenate([[0], E, [T]])); g.shuffle(d); null.append(best(np.cumsum(d)[:-1], T)[0])
    tried += 1; null = np.array(null); print(f"{os.path.basename(r[4])[:40]}\t{T:.0f}\t{len(E)} ends\tz {b[0]:.1f}\tlength {b[1]:.1f}\tphase {b[2]:.0f}\tin window {b[3]}\tshuffled: highest {null.max():.1f}, middle {np.median(null):.1f}\tp {(1 + (null >= b[0]).sum()) / (1 + len(null)):.3f}", flush=True)
print("tried", tried)
