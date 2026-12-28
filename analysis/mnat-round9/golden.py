"""golden.py OUTDIR: the two leads in GOLDEN. Run from the project folder."""
import sys; sys.path.insert(0, "analysis/mnat-round9"); from minus import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
D1, D2 = 4273.5295994, 6361.3611985; G = "*GOLDEN*"
def go(n, ta, tb, w=10):
    a = load(G, 0, ta, w); b = load(G, 0, tb-.05, w+.1); A = a.copy()
    # line-up in steps of 0.25 s, at 8,000 a second
    q = []
    for j in range(0, len(a)-4000, 2000):
        c = correlate(b[j:j+4000+800], a[j:j+4000], "valid", "fft"); i = int(np.argmax(np.abs(c))); q.append((i-400, round(float(c[i]/np.sqrt((a[j:j+4000]**2).sum()*(b[j+i:j+i+4000]**2).sum()+1e-20)), 3)))
    print("\n", n, "%.2f / %.2f" % (ta, tb)); print("  shift (samples), likeness every 0.25 s:", q)
    r, s, cov, sh = run(a, b); ev = events(r, s, cov); print("  rest under the playing", cov.round(1), "events", [tuple(round(float(v), 2) for v in e) for e in ev])
    c = correlate(b, a, "valid", "fft"); i = int(np.argmax(np.abs(c))); b = b[i:i+len(a)]; XA, XB = spec(a), spec(b); pw = lambda Z: np.abs(Z)**2; k = np.ones(XA.shape[1], bool)
    for _ in range(4): H = (XA[:, k]*XB[:, k].conj()).sum(1)/(pw(XB[:, k]).sum(1)+1e-12); R = XA-H[:, None]*XB; rv = pw(R)[28:316].sum(0); k = rv <= np.quantile(rv, .67)
    for t, d, *_ in ev:
        z = slice(int(t*SR/186), int((t+d)*SR/186)+1); f = lambda Z: 10*np.log10(pw(Z[28:316, z]).sum(0).mean()+1e-20); print("   %.2f s: first playing %.1f, other %.1f, rest %.1f dBFS; pitches of the rest" % (ta+t, f(XA), f(H[:, None]*XB), f(R)), [int(v*SR/744) for v in np.argsort(-pw(R[:, z]).mean(1))[:12]])
    return XA, H[:, None]*XB, R
o = [go("a, playings 1 and 2", 7790-D1, 7790), go("a, playings 2 and 3", 7790, 7790+D2), go("a, playings 1 and 3", 7790-D1, 7790+D2), go("b", 10597, 10597+D2), go("b, 5 s later", 10602, 10602+D2)]
fig, ax = plt.subplots(5, 3, figsize=(18, 20))
for r, z in zip(ax, o):
    for x, Z, n in zip(r, z, ("one playing", "the other", "rest")): x.imshow(20*np.log10(np.abs(Z[:372])+1e-9), origin="lower", aspect="auto", extent=(0, 10, 0, 4000), vmin=-100, vmax=-35, cmap="gray"); x.set_title(n)
plt.tight_layout(); plt.savefig(sys.argv[1]+"/golden.png", dpi=60)
