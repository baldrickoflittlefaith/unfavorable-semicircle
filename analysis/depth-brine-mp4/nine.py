"""Step 5: the nine other BRINE sounds. ORDER=... PYTHON -B nine.py WORK > nine.txt"""
from lib import *; import joined as J, coder, pickle; from scipy.signal import resample_poly
WORK = pathlib.Path(sys.argv[1]); C = np.load(WORK/"pieces.npy"); M = pickle.load(open(WORK/"weights_all.pkl", "rb")); r = 4410; BD = ((40, 1700), (200, 1700)); NF = 1 << 20; T = coder.learn()
CD = {b: resample_poly(bp(C[:, N:-N], *b).astype("f8"), 1, 10, axis=1) for b in BD}; LO = {}
for b, c in CD.items(): e = np.apply_along_axis(lambda x: np.convolve(x**2, np.ones(3528), "valid"), 1, c); LO[b] = e.argmax(1)
def search(y):
    """{(band, whole or loudest 0.8 s, direction)}: per piece best score and its time (start of the piece's cut)"""
    o = {}
    for b in BD:
        z = resample_poly(bp(y, *b), 1, 10); F = sf.rfft(z, NF); cs = np.r_[0, np.cumsum(z**2)]
        for kind in (0, 1):
            for w in (1, -1):
                v = []
                for j in range(100):
                    q = CD[b][j]; i0 = 0
                    if kind: i0 = LO[b][j]; q = q[i0:i0+3528]
                    q = q[::w]; s = sf.irfft(F*np.conj(sf.rfft(q, NF)), NF)[:len(z)-len(q)+1]/np.sqrt((cs[len(q):]-cs[:-len(q)]+1e-12)*(q@q)); i = int(s.argmax()); v.append((float(s[i]), j+1, (i-i0)/r-N/R))
                o[b, kind, w] = v
    return o
def clean(w, m):
    n = min(w.shape[1], m.shape[1]); n = (n-448)//N*N; w, m = w[:, 448:448+n], m[:, 448:448+n]; B, lev, lock, _, _ = J.basis(w, m, n, n); return imdct(J.apply(B, lev, lock, M)), imdct(B[0]), lock
hum = lambda y: db((lambda z: (z[:len(z)//4410*4410].reshape(-1, 4410)**2).mean(1))(bp(y, 40, 200)))
KN = ["whole", "loudest 0.8 s"]; S = {}; hm = {}
for n in (1, 4, 5, 6, 10, 11, 12, 13, 15): y, yw, lock = clean(webm(n), mp4(n)); S[n] = search(y); hm[n] = hum(y); np.save(WORK/f"clean{n}.npy", y.astype("f4")); print(f"BRINE {n}: right a plain multiple of left in {lock[:, :16].mean():.2%} of the MP4's block-bands under 1,700 Hz", flush=True)
bar = {}
for b in BD:
    for k in (0, 1):
        bk = max((max(S[n][b, k, -1])+(n,) for n in S)); bar[b, k] = bk[0]; fw = sorted((v+(n,) for n in S for v in S[n][b, k, 1]), reverse=True)[:4]; print(f"(a) {b[0]}-{b[1]} Hz, {KN[k]}: best backwards in any of the nine {bk[0]:.3f} (piece {bk[1]}, BRINE {bk[3]}); best forwards: " + "; ".join(f"{v[0]:.3f} piece {v[1]}, BRINE {v[3]} at {v[2]:.1f} s" for v in fw)+f" | above: {sum(v[0] > bk[0] for v in fw)}, 0.5 or more: {sum(v[0] >= .5 for v in fw)}")
# (b) hum: the bar is the highest 0.1 s of plain hiss in the six files that hold the recording, 3 s away from it
ref = []; inside = []
for n in (0, 2, 3, 7, 8, 9):
    y, _, _ = clean(webm(n), mp4(n)); h = hum(y); t = (np.arange(len(h))*4410+448)/R; out = np.ones(len(h), bool)
    for q, a, b in PL.values():
        if q == n: out &= (t < a-3) | (t > b+3); inside += list(h[(t > a+.1) & (t < b-.2)])
    ref.append(h[out & (t > 1) & (t < 178)])
ref = np.concatenate(ref); print(f"(b) 40-200 Hz per 0.1 s: plain hiss of the six, middle {np.median(ref):.1f} dB, 99.99% {np.quantile(ref, .9999):.1f}, highest {ref.max():.1f}; inside the places, middle {np.median(inside):.1f}, lowest {np.min(inside):.1f}")
for n, h in hm.items(): t = (np.arange(len(h))*4410+448)/R; k = (h > np.quantile(ref, .9999)) & (t > 1) & (t < 178); print(f"   BRINE {n}: middle {np.median(h):.1f}, highest {h[(t > 1) & (t < 178)].max():.1f} dB; moments above the 99.99% bar:", [(round(float(a), 1), round(float(v), 1)) for a, v in zip(t[k], h[k])][:12])
# (c) own mix: how faint is still found?
L = webm(1)[0].astype("f8"); L = L[448:448+(180*R//N-1)*N]; g1 = .25*0+float(np.median([np.load(WORK/"places.npz")[f"{p}/grid"][4] for p in PL])); rng = np.random.default_rng(6)
for a in (0, 10, 15, 20, 25, 30, 35, 40):
    d = np.zeros(len(L)); it = [(int(k)+1, int((i*8+1+rng.uniform(0, 4))*R)) for i, k in enumerate(rng.permutation(100)[:22])]
    for k, t in it: d[t:t+LEN] += C[k-1]*g1*10**(-a/20)
    Lm = L+d*G3/(1-G3**2); w = coder.vorbis(Lm, d+L*(1/1.6705-G3), 0, WORK/"own.ogg"); lw, rw = mdct(w[0].astype("f8")), mdct(w[1].astype("f8")); h = (mdct(d)**2).sum(1) < 1e-9; D = rw-J.fit(lw, rw, h)[J.wide]*lw; E, lock = coder.aac(Lm, d, T, rng); X = lw-mdct(Lm); X = X*0
    s_ = lambda Q: np.add.reduceat(Q**2, SFB[:-1], 1); lev = s_(D); lev = (lev+np.r_[lev[:1], lev[:-1]]+np.r_[lev[1:], lev[-1:]])/3/np.median(s_(lw), 0); y = imdct(J.apply(np.stack([D, E, X]), lev, lock, M)); o = {}
    for nm, yy in (("joined", y), ("webm", imdct(D)), ("mp4", imdct(E))):
        q = search(yy)
        for b in BD:
            for k in (0, 1): o[nm, b, k] = sum(q[b, k, 1][p-1][0] > max(bar[b, k], max(q[b, k, -1])[0]) and abs(q[b, k, 1][p-1][2]-t/R) < .05 for p, t in it)
    print(f"(c) {a} dB fainter than in BRINE's places, found of 22: " + " | ".join(f"{nm}: " + ", ".join(f"{b[0]}-{b[1]} {KN[k]} {o[nm, b, k]}" for b in BD for k in (0, 1)) for nm in ("joined", "webm", "mp4")), flush=True)
