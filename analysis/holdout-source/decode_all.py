"""decode_all.py [CHARACTERS] : the 16-bit numbers of every noise, both channels, with the chain of calibrate.py; then the long sound with its gaps, asm.npz. Run it in two halves at once if wished; the last run writes asm.npz. About 1 minute a noise."""
from chain import *
d = np.load(OUT+"chain_measured.npz"); nodes, k, h, dc, C = [d[x] for x in ("nodes", "k", "h", "dc", "C")]; f = lambda c: OUT+"d_%d.npy" % ord(c)
SILENT = {1: [(26402, 32500), (40006, 10**9)], 3: [(-10**9, 22868), (26380, 10**9)]} # numbers whose raw byte pairs all agree
def prior(s, v):
    mu, sd = pr(False, False)(s, v); m2, s2 = pr(True, True)(s, v); q = np.zeros(s.N, bool)
    for ch, R in SILENT.items():
        i = np.flatnonzero(s.ph[:-1] == ch); t = s.j[i]//4; k = i[np.any([(t >= a) & (t < b) for a, b in R], 0)]; q[k] = q[k+1] = True
    return np.where(q, m2, mu), np.where(q, s2, sd)
def decode2(r):
    R = np.interp(r.q, nodes, k, right=0); v = solve3(r, np.zeros(r.N), R, h, dc, C, pr(False, False), 8, 150)
    for _ in range(4): v = solve3(r, v, R, h, dc, C, prior, 2, 300)
    return v, miss2(r, v, R, h, dc, C)
for c in (sys.argv[1] if len(sys.argv) > 1 else "".join(key.values())):
    if os.path.exists(f(c)): continue
    v, m = decode2(Run(c)); np.save(f(c), v); print(repr(c), m, flush=True)
if not all(os.path.exists(f(c)) for c in key.values()): sys.exit("more noises to do")
NF = int((53*L-c0)/8.82)//4+2; X = {q: np.full(NF, np.nan) for q in ("x1", "x3", "h1", "h3")}
for g in key:
    r = Run(key[g]); v = np.load(f(key[g]))
    for ch in (1, 3): l, H, j = numbers(r, v, g, ch); H = np.clip(H, -127, 128); X["x%d" % ch][j//4] = 256*np.round(H)+np.clip(l, 0, 255); X["h%d" % ch][j//4] = H
np.savez(OUT+"asm.npz", **X)
print("noise: spread of the high bytes, channel 1 and 3"); print("  ".join("%s %.0f %.0f" % (c if c != " " else "space", *[np.nanstd(X[q][int(AL.index(c)*L/35.28)+20:int((AL.index(c)+1)*L/35.28)-20]) for q in ("h1", "h3")]) for c in AL if c in I))
a, b = X["h1"][22880:26250], X["h3"][22880:26250]; r = lambda s: np.corrcoef(*[z[np.isfinite(a[300:-300]) & np.isfinite(b[300+s:len(b)-300+s])] for z in (a[300:-300], b[300+s:len(b)-300+s])])[0, 1]; print("s, t, u: likeness of the two channels", round(r(0), 3), "; channel 3 moved by 1, 2, 5, 20, 100, 300 numbers:", [round(r(s), 2) for s in (1, 2, 5, 20, 100, 300)])
h1 = X["h1"]; t = np.arange(len(h1)); y1 = np.where(np.isfinite(h1) & ((t < 26200) | ((t > 32800) & (t < 40000))), np.clip(np.nan_to_num(h1), -50, 95), 0); w = np.hanning(31); z = np.convolve(y1*np.exp(-2j*np.pi*.13542*t), w/w.sum(), "same"); z = z**2/(abs(z)+1e-9); fs = np.linspace(-3e-4, 3e-4, 4001); s = np.array([abs(np.sum(z*np.exp(-4j*np.pi*q*t))) for q in fs])/abs(z).sum(); i = s.argmax(); print("tone %.7f of the rate; one phase through all gaps %.2f, next frequency %.2f" % (.13542+fs[i], s[i], s[abs(fs-fs[i]) > 2e-5].max()))
