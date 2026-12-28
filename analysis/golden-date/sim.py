"""sim.py OUT L : records made with each of the three dates by the filter of B3, cut off, with the real leftovers as noise; then read with maps fitted anew on them. Does the machine give t = -1, 0, +1, and are the high controls right?"""
import sys; from line import *; from variants import make; from decide import errors, HIGH, ALL; OUT, L = sys.argv[1], int(sys.argv[2]); rng = np.random.default_rng(5)
D, m = make("B3", OUT); K, S = m.fit(D, ALL, D.w); base = bases(D, K, S); M = D.V@K.T+S; reg = np.where(D.T[:, None] == 0, REG[0][None], REG[1][None]); Z0 = D.Z.copy(); N = []
for i in range(len(Z0)): r = (Z0[i]-M[i])[reg[i] & D.ok[i] & (M[i] > 1.5) & (M[i] < 250)]; N.append(r[abs(r) < 8])
N = [r for r in N if len(r) > 200]
for nm, c in (("March", (159, 210)), ("April", (160, 209)), ("June", (161, 208))):
    v = base.copy()
    for a in (16, 130): v[:, a+5-A] = c[0]; v[:, a+6-A] = c[1]; v[:, a+7-A] = 1
    Z = np.clip(v@K.T+S, -1, 256)
    for i in range(len(Z)):
        j = 0
        while j < Z.shape[1]: r = N[rng.integers(len(N))]; r = r[:Z.shape[1]-j]; Z[i, j:j+len(r)] += r; j += len(r)
    E = load(OUT); E.Z = Z; E.ok = (Z > 1.5) & (Z < 250); E.near[:] = False
    for tag, mp in (("B3", make("B3", OUT)[1]), ("B5", make("B5", OUT)[1]), ("free taps", FIR(L))):
        f = lambda k: mp.fit(E, k, E.w); K1, S1 = f(ALL); b = bases(E, K1, S1); r = [mean(*pool(E, K1, S1, b, 0, a)[1:]) for a in (22, 136)]; e = np.mean(r, 0); H = errors(E, f, b, False, 0., HIGH); print("%-6s read with %-9s: byte 5 %.2f, 6 %.2f, t %+.2f; high controls along the line: mean %+.2f spread %.2f" % (nm, tag, *e, ((e[0]-160)-(e[1]-209))/2, ((H[:, 0]-H[:, 1])/2).mean(), ((H[:, 0]-H[:, 1])/2).std(ddof=1)), flush=True)
