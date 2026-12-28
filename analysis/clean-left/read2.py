"""read2.py SOLVED.npz TABLE [K] : holds the line ends at 13 and 10, solves for the characters, compares them with "code page 437 turned into Windows-1252". TABLE = bestfit1252.txt of the Unicode consortium. Run: PYTHON -B read2.py OUT.npz bestfit1252.txt"""
import sys, codecs; from lib import *; import solve as S
N = 767; FREE = [*range(27, 49), *range(691, 701)]                          # places left free: the irregular part and the end of the list
def pairs():
    """Place of each line's character for lines 1 to 255 (character number: place); line ends at place+1, +2. The list starts at place 701; one place more than three a line lies among 32 to 38."""
    pos = {c: (701+3*(c-1)) % N for c in range(1, 32)}; pos.update({c: 49+3*(c-40) for c in range(40, 254+1)}); return pos
def best(path):
    """Unicode to Windows-1252, Microsoft's table."""
    t = {}; on = False
    for l in open(path, encoding="latin-1"):
        w = l.split()
        if l.startswith("WCTABLE"): on = True; continue
        if l.startswith("ENDCODEPAGE"): break
        if on and len(w) > 1 and w[0][0] in "0123456789abcdefABCDEF": t[int(w[0], 16)] = int(w[1], 16)
    return t
LOWSIGNS = "\0\u263a\u263b\u2665\u2666\u2663\u2660\u2022\u25d8\u25cb\u25d9\u2642\u2640\u266a\u266b\u263c\u25ba\u25c4\u2195\u203c\u00b6\u00a7\u25ac\u21a8\u2191\u2193\u2192\u2190\u221f\u2194\u25b2\u25bc"
def predict(cp, table):
    t = best(table); r = {}
    for c in range(1, 256):
        u = LOWSIGNS[c] if c < 32 else "\u2302" if c == 127 else bytes([c]).decode(cp, "replace"); r[c] = t.get(ord(u), 63)
    return r
def held(u, y, p, K, pair, pos, use0=None, it=6):
    """Line ends held at pair. Returns the values, the misfit, the spread of each free value from the misfit."""
    A = S.matrix(u, p, K); fixed = np.zeros(N, bool); v = np.zeros(N)
    for c, k in pos.items():
        for j, q in enumerate(pair): fixed[(k+1+j) % N] = True; v[(k+1+j) % N] = q
    fixed[FREE] = False; v[FREE] = 0
    F = ~fixed; y = y-A[:, fixed]@v[fixed]; Y = y+A[:, fixed]@v[fixed]; fl = Y < .8; use = ~fl; B = np.c_[A[:, F], np.ones(len(u))]
    for _ in range(it):
        G = B[use].T@B[use]+1e-6*np.eye(F.sum()+1); b = np.linalg.solve(G, B[use].T@y[use]); m = B@b; M = m+A[:, fixed]@v[fixed]; new = (~fl) | (M > Y+.3)
        if (new == use).all(): break
        use = new
    ms = np.where(fl, np.maximum(M-Y, 0), M-Y); e = np.sqrt((ms**2).mean()); out = v.copy(); out[F] = b[:-1]; global DC; DC = b[-1]; sd = np.zeros(N); sd[F] = np.sqrt(np.diag(np.linalg.inv(G))[:-1])*e*np.sqrt(8); return out, e, sd
if __name__ == "__main__":
    z = np.load(sys.argv[1]); u, y = z["u"], z["y"]; pos = pairs(); t = min((held(u, y, p, K, (13, 10), pos)[1], p, K) for p in np.arange(-.03, .0301, .01)+float(z["p"]) for K in (360, 363, 366, 369, 372, 375, 378, 381)); e, p, K = t
    print("line ends held at 13 and 10: misfit of the wave %.3f step, start %.3f, highest pitch %d (%.1f%%); values free: misfit %.3f" % (e, p, K, K/3.835, np.sqrt((S.fit(u, y, float(z["p"]), int(z["K"]), it=8)[2]**2).mean())))
    print("other line ends:", "; ".join("%d %d: %.3f" % (*q, min(held(u, y, pp, KK, q, pos)[1] for pp in np.arange(-.06, .0601, .02) for KK in (366, K, 381))) for q in ((10, 13), (11, 11), (0, 0), (32, 32), (13, 13), (10, 10), (12, 10), (13, 9), (14, 10))))
    b, e, sd = held(u, y, p, K, (13, 10), pos); np.savez(sys.argv[1].replace(".npz", "-held.npz"), b=b, sd=sd, p=p, K=K)
    print("constant height %+.2f\nplaces 21 to 51: " % DC+" ".join("%.1f" % v for v in b[21:52])+"\nplaces 685 to 712 (0 = 767): "+" ".join("%.1f" % v for v in b[685:713]))
    pr = predict("cp437", sys.argv[2]); d = np.array([b[pos[c]]-pr[c] for c in pos]); cs = np.array(list(pos))
    print("off set of all read characters from the prediction: middle %+.2f" % np.median(d))
    for nm, lo, hi in (("1 to 31", 1, 31), ("40 to 126", 40, 126), ("127 to 159", 127, 159), ("160 to 254 (TEST)", 160, 254)):
        q = (cs >= lo) & (cs <= hi); print("  characters %-18s %3d read; within 0.5: %3d, 1: %3d, 2: %3d; root mean square miss %.2f; worst %s" % (nm, q.sum(), *[(np.abs(d[q]) < w).sum() for w in (.5, 1, 2)], np.sqrt((d[q]**2).mean()), ["%d: %.1f for %d" % (c, b[pos[c]], pr[c]) for c in cs[q][np.argsort(-np.abs(d[q]))[:4]]]))
    print("wrong tables, characters 160 to 254 within 2:", end=" ")
    T = [c for c in range(160, 255)]; al = {"437": pr, "437 one line later": {c: pr[c-1] for c in T}, "437 one line earlier": {c: pr[c+1] for c in T}, "850": predict("cp850", sys.argv[2]), "852": predict("cp852", sys.argv[2]), "Windows-1252 itself": {c: c for c in T}, "437, no nearest signs (?)": {c: (lambda s: s.encode("cp1252", "replace")[0])(bytes([c]).decode("cp437")) for c in T}}
    print("; ".join("%s: %d of 95" % (k, sum(abs(b[pos[c]]-q[c]) < 2 for c in T)) for k, q in al.items()))
    for c in range(1, 256):
        if c in pos: print("%d:%.1f±%.1f/%d" % (c, b[pos[c]], sd[pos[c]], pr[c]), end="\n" if c % 10 == 0 else "  ")
