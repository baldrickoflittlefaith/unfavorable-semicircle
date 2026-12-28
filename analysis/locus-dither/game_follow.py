"""game_follow.py SODIR VDIR: LOCUS 2, 14 and 6 with the state known from LOCUS 2's block starts (1,948,683,888 draws before sample 0) and no search: which shift makes the predicted low bytes of the first 40 values after each block start agree? Expected samples of the first high byte: -22, and 4,716,896 further on for each cut."""
import sys, numpy as np
from readnoise import NS, L, LOW; from blockstate import setup, block; from follow_all import jump; from game import heights
B = 220500; D0 = 1948683888; g = setup(sys.argv[1]); V = sys.argv[2]
for N, s0 in ((2, -22), (14, 4716896 - 22), (6, 2 * 4716896 - 22)):
    S = np.zeros(801); c = 0; own = []
    for k in range(-(-(s0 + 3000) // B), (s0 + 4716000) // B):
        a = k * B - s0 - 400; X, _ = heights(V, N, a, 900); b = np.abs(X[:, 1:] - L).argmin(1).astype("u1"); lk = -.5 * ((X[:, :1] - LOW[b]) / .35) ** 2; lk = np.logaddexp(lk, np.log(.002)).astype("f4"); lk -= lk.max(1, keepdims=True); s = jump(1, D0 + 2 * k * B)
        r = np.array([block(g, 0, s, b[o:o + 40], lk[o:o + 40].copy())[1] for o in range(801)]); S += r; c += 1; own.append(int(r.argmax()) - 400)
    q = np.argsort(-S)[:2]; o = int(q[0]) - 400; print(f"LOCUS {N}: {c} block starts; best shift {o:+d} ({S[q[0]]/c:.1f} a block), next {int(q[1])-400:+d} ({S[q[1]]/c:.1f}), middle {np.median(S)/c:.1f}; best by itself in {own.count(o)} of {c}. First high byte = sample {s0 - o:,}", flush=True)
