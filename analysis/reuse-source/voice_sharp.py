"""voice_sharp.py FILE.npz: is U190's (or U94's) own error in the Twitter clips? See CHECKS.txt, sharper test."""
import sys, numpy as np
z = np.load(sys.argv[1]); N = list(z["names"]); rng = np.random.default_rng(0); I = rng.integers(0, 36, (4000, 36))
def own(G, v, p, q): i, j, k = (N.index(x) for x in (v, p, q)); return G[:, i, i]-G[:, i, k]-G[:, j, i]+G[:, j, k]
for b, nm in (("b0", "90-1,700 Hz"), ("b1", "4,900-12,900 Hz")):
    G = z[b]; print("==", nm)
    for V, W, Bs, Ts in (("U190", "U94", ("B72", "B94"), ("T", "P")), ("U94", "U190", ("B72", "B94"), ("T", "P")), ("kcU", "kcU2", ("kB0", "kU0b"), ("kcT", "kcP", "kcT0", "kcP0", "kT0", "kTw")), ("kcU2", "kcU", ("kB0", "kU0b"), ("kcT", "kcP", "kcT0", "kcP0"))):
        if V not in N: continue
        E = np.mean([own(G, V, W, q) for q in Bs], 0); se = E[I].mean(1).std(); print("  %s: own error E %.2e, standard error %.1e (%.1f of them), seen from %s; above 0 in %d of 36 letters" % (V, E.mean(), se, E.mean()/se, " and ".join(Bs), (E > 0).sum()))
        for t in Ts: x = own(G, V, W, t); r = x[I].mean(1)/E[I].mean(1); print("     %-5s s = %6.3f (%.3f to %.3f)  letters nearer 0 than E: %d of 36" % (t, x.mean()/E.mean(), *np.percentile(r, [2.5, 97.5]), (abs(x) < abs(x-E)).sum()))
