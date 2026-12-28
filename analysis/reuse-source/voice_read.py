"""voice_read.py FILE.npz: tables from voice.py. G holds, for each letter, the inner products of all versions, as shares of the letter's sound."""
import sys, numpy as np
z = np.load(sys.argv[1]); N = list(z["names"]); rng = np.random.default_rng(0)
def ip(G, a, b, c, d): i, j, k, l = (N.index(x) for x in (a, b, c, d)); return G[:, i, k]-G[:, i, l]-G[:, j, k]+G[:, j, l]      # (a-b)(c-d)
def rat(x, y): n = len(x); b = [x[i].sum()/y[i].sum() for i in rng.integers(0, n, (4000, n))]; return "%.3f (%.3f to %.3f), letters over 0.5: %d of %d" % (x.sum()/y.sum(), *np.percentile(b, [2.5, 97.5]), (x > .5*y).sum(), n)
for b, nm in (("b0", "90-1,700 Hz"), ("b1", "4,900-12,900 Hz")):
    G = z[b]; print("==", nm, "| differences between versions, share of the sound (all letters)"); 
    for i in N: print("  %6s" % i, " ".join("%8.1e" % ip(G, i, j, i, j).mean() for j in N))
    PUB = {"U190": ("B72", "B94"), "U94": ("B72", "B94"), "B72": ("U190", "U94"), "B94": ("U190", "U94")}
    for V, (q, q2) in PUB.items():
        base = ip(G, V, q, V, q2); print("  %s's own error, seen from %s and %s: %.2e" % (V, q, q2, base.mean()))
        for t in [t for t in ("T", "P", "kT", "kTb", "kT0", "kP0") if t in N]:
            for Q in (q, q2): print("     %-4s with %-4s r = %s" % (t, Q, rat(ip(G, V, t, V, Q), base)))
    for t, p, u, v in (("T", "P", "U190", "B72"), ("T", "P", "U190", "B94"), ("T", "P", "U94", "B72"), ("T", "P", "B72", "U190"), ("T", "P", "B94", "U190"), ("kT0", "kP0", "kU0", "kB0"), ("kTw", "kPw", "kU0", "kB0")):
        if all(x in N for x in (t, p, u, v)): e = ip(G, "B72", "U190", "B72", "U94") if t[0] != "k" else ip(G, "kB0", "kU0", "kB0", "kU0b"); print("  X: (%s - %s)(%s - %s) over B72-type own error = %s" % (t, u, p, v, rat(ip(G, t, u, p, v), e)))
