"""vorbis_step.py FILE.ogg V.npy SECONDS R.npy...: reads the rounding step (floor 1 curve) of each long Vorbis block, checks it on the decoded sound, and compares V's own rounding error with R - V.
FILE.ogg holds V's Vorbis stream (ffmpeg -c copy). V.npy and R.npy come from pieces.py."""
import os, sys, numpy as np
from scipy.fft import rfft, irfft
from scipy.optimize import least_squares
FS = 44100; N = 1 << 18; G = 44100; L = N+2*G; OUT = os.environ.get("LINES", "")          # LINES: folder prefix for figure.py's numbers
class Bits:
    def __init__(s, b): s.v = int.from_bytes(b, "little"); s.p = 0
    def __call__(s, n): r = (s.v >> s.p) & ((1 << n)-1); s.p += n; return r
def packets(fn):
    d = open(fn, "rb").read(); p = 0; part = []; out = []
    while p < len(d):
        assert d[p:p+4] == b"OggS"; n = d[p+26]; q = p+27+n
        for l in d[p+27:p+27+n]:
            part.append(d[q:q+l]); q += l
            if l < 255: out.append(b"".join(part)); part = []
        p = q
    return out
il = lambda x: x.bit_length() if x > 0 else 0
def setup(b, ch):
    r = Bits(b); r.p = 56; books = []
    for _ in range(r(8)+1):
        assert r(24) == 0x564342; dim, ent = r(16), r(24); ln = [0]*ent
        if r(1):
            c = 0; l = r(5)+1
            while c < ent: n = r(il(ent-c)); ln[c:c+n] = [l]*n; c += n; l += 1
        else:
            sp = r(1)
            for i in range(ent): ln[i] = r(5)+1 if (not sp or r(1)) else 0
        t = r(4)
        if t:
            r(32); r(32); vb = r(4)+1; r(1)
            if t == 1:
                k = 0
                while (k+1)**dim <= ent: k += 1
            else: k = ent*dim
            for _ in range(k): r(vb)
        tab = {}; free = {0: [0]}                 # code words in order: lowest free leaf of each length
        av = [None]*33; first = True
        for i, l in enumerate(ln):
            if not l: continue
            if first:
                tab[(l, 0)] = i; first = False
                for z in range(1, l+1): av[z] = 1 << (32-z)
                continue
            z = l
            while z > 0 and av[z] is None: z -= 1
            c = av[z]; av[z] = None; tab[(l, c >> (32-l))] = i
            for y in range(l, z, -1): av[y] = c+(1 << (32-y))
        books.append(tab)
    for _ in range(r(6)+1): r(16)
    floors = []
    for _ in range(r(6)+1):
        assert r(16) == 1; pc = [r(4) for _ in range(r(5))]; cl = []
        for _ in range(max(pc)+1 if pc else 0):
            d = r(3)+1; s = r(2); m = r(8) if s else 0; cl.append((d, s, m, [r(8)-1 for _ in range(1 << s)]))
        mul = r(2)+1; rb = r(4); X = [0, 1 << rb]
        for c in pc: X += [r(rb) for _ in range(cl[c][0])]
        floors.append((pc, cl, mul, X))
    for _ in range(r(6)+1):
        r(16); r(24); r(24); r(24); k = r(6)+1; r(8); cs = []
        for _ in range(k): lo = r(3); cs.append(lo | (r(5) << 3 if r(1) else 0))
        for c in cs: r(8*bin(c).count("1"))
    maps = []
    for _ in range(r(6)+1):
        r(16); sm = r(4)+1 if r(1) else 1
        if r(1):
            for _ in range(r(8)+1): r(2*il(ch-1))
        r(2)
        if sm > 1: r(4*ch)
        fl = []
        for _ in range(sm): r(8); fl.append(r(8)); r(8)
        maps.append(fl)
    modes = []
    for _ in range(r(6)+1): f = r(1); r(32); modes.append((f, r(8)))
    assert r(1); return books, floors, maps, modes
def word(r, tab):
    c = 0
    for l in range(1, 33):
        c = c << 1 | r(1)
        if (l, c) in tab: return tab[(l, c)]
    raise ValueError
def curve(r, fl, books, n):
    pc, cl, mul, X = fl
    if not r(1): return None
    R = [256, 128, 86, 64][mul-1]; b = il(R-1); Y = [r(b), r(b)]
    for c in pc:
        d, s, m, sub = cl[c]; v = word(r, books[m]) if s else 0
        for _ in range(d): k = sub[v & ((1 << s)-1)]; v >>= s; Y.append(word(r, books[k]) if k >= 0 else 0)
    F = Y[:2]; use = [1, 1]
    def point(x0, y0, x1, y1, x): dy = y1-y0; o = abs(dy)*(x-x0)//(x1-x0); return y0-o if dy < 0 else y0+o
    for i in range(2, len(X)):
        lo = max((j for j in range(i) if X[j] < X[i]), key=lambda j: X[j]); hi = min((j for j in range(i) if X[j] > X[i]), key=lambda j: X[j])
        p = point(X[lo], F[lo], X[hi], F[hi], X[i]); v = Y[i]; h = R-p; w = min(h, p)*2
        if v: use[lo] = use[hi] = 1; use.append(1); F.append((v-p+p if h > p else p-v+h-1) if v >= w else (p-(v+1)//2 if v & 1 else p+v//2))
        else: use.append(0); F.append(p)
    o = [i for i in np.argsort(X) if use[i]]; out = np.zeros(max(n, X[1])+1); x0, y0 = 0, F[o[0]]*mul
    for i in o[1:]:                                # Bresenham line, as the format asks
        x1, y1 = X[i], F[i]*mul; dy = y1-y0; ad = x1-x0; ba = int(dy/ad); sy = ba-1 if dy < 0 else ba+1; a = abs(dy)-abs(ba)*ad; y = y0; e = 0; out[x0] = y
        for x in range(x0+1, x1):
            e += a
            if e >= ad: e -= ad; y += sy
            else: y += ba
            out[x] = y
        x0, y0 = x1, y1
    out[x0:] = y0; return 1.0649863e-07*np.exp(out[:n]*np.log(1/1.0649863e-07)/255)
pk = packets(sys.argv[1]); idh = pk[0]; ch = idh[11]; bs = (1 << (idh[28] & 15), 1 << (idh[28] >> 4)); books, floors, maps, modes = setup(pk[2], ch); mb = il(len(modes)-1); pk = pk[3:]
long = np.array([modes[(p[0] >> 1) & ((1 << mb)-1)][0] if p else 0 for p in pk]); size = np.where(long, bs[1], bs[0]); M = bs[1]//2
centre = np.r_[0, np.cumsum(size[:-1]//4+size[1:]//4)]          # middle of each block; decoded sound starts at the first block's middle
print("blocks", bs, "long %.4f of %d" % (long.mean(), len(pk)), "average %.1f kbit/s" % (sum(map(len, pk))*8/centre[-1]*FS/1000))
V = np.load(sys.argv[2]).astype(float); sec = float(sys.argv[3]); at = [int(x) for x in np.linspace(60*FS, (sec-70)*FS, 40)]; F = np.fft.rfftfreq(L, 1/FS)
n = np.arange(2*M); win = np.sin(np.pi/2*np.sin(np.pi*(n+.5)/(2*M))**2); J = np.arange(1, 24); T = np.sqrt(2/M)*win[:, None]*np.cos(np.pi/M*(n[:, None]+.5+M/2)*(J+.5)); K = np.sqrt(M/2)
def grid(off):
    Z = []
    for k, a in enumerate(at):
        for i in np.nonzero((centre+off > a+M) & (centre+off < a+N-M))[0]:
            if long[i-1] and long[i] and long[i+1]: Z.append((k, i, int(centre[i]+off-a+G-M)))
    return Z
def step(i): r = Bits(pk[i]); r(1); md = modes[r(mb)]; r(2); return curve(r, floors[maps[md[1]][0]], books, M)
lines = lambda x, Z: np.array([x[k, s:s+2*M]@T for k, i, s in Z])
best = None
for off in range(-3*M, 3*M+1, 64):
    Z = grid(off)[::200]; st = np.array([step(i)[J]*K if step(i) is not None else np.full(len(J), np.nan) for k, i, s in Z]); q = lines(V, Z)/st; e = np.nanmean(abs(q-np.round(q))[:, :7]); best = min(best or (9, 0), (e, off))
print("line-up of blocks: off by %d samples; lines over step differ from whole numbers by %.4f on average (chance 0.25)" % (best[1], best[0]))
Z = grid(best[1]); S = [step(i) for k, i, s in Z]; ok = [s is not None for s in S]; Z = [z for z, o in zip(Z, ok) if o]; st = np.array([s[J]*K for s, o in zip(S, ok) if o]); C = lines(V, Z); q = C/st
print("all %d long blocks: distance from whole numbers, middle %.5f, 99%% %.4f" % (len(Z), np.median(abs(q-np.round(q))), np.percentile(abs(q-np.round(q)), 99)))
b = J <= 7; E = (st[:, b]**2/12).sum()/(C[:, b]**2).sum(); print("V's own rounding error, 22-172 Hz: E = %.3e of the sound; middle size of a line %.1f steps" % (E, np.median(abs(q[:, b]))))
def H(p, F): return p[0]*np.exp(-2j*np.pi*F*p[1]/FS)*(1j*F/(1j*F+p[2]))
f = np.fft.rfftfreq(N, 1/FS); w = np.hanning(N); m = (f >= 1) & (f < 170); cen = lambda x: rfft(x[G:G+N]*w)[m]; SV = np.array([cen(x) for x in V])
for nm in sys.argv[4:]:
    R = np.load(nm).astype(float); SR = np.array([cen(x) for x in R]); D = np.zeros((40, 2)); P = {}; kk = np.array([z[0] for z in Z])
    for h in (0, 1):
        i = np.arange(40) % 2 != h
        def e(p): z = (SR[i]-H(p, f[m])*SV[i]).ravel(); return np.r_[z.real, z.imag]
        p = least_squares(e, [1, 0, 1.], x_scale=[.01, .1, 1], bounds=([.5, -20, 0], [2, 20, 20])).x
        P[h] = p; g = np.array([irfft(rfft(x)*H(p, F), L) for x in V]); a = lines(g, Z)[:, b]; r = lines(R, Z)[:, b]
        for k in range(h, 40, 2): u = kk == k; D[k] = ((r[u]-a[u])**2).sum(), (a[u]**2).sum()
    if OUT:            # for figure.py: R with its low cut undone, in units of V's step
        U = np.zeros((len(Z), 5))
        for h in (0, 1): u = kk % 2 == h; h1 = np.where(F > 1, H(P[h], np.maximum(F, 1)), np.inf); U[u] = (lines(np.array([irfft(rfft(x)/h1, L) for x in R]), Z)/st)[u][:, 2:7]
        np.save(OUT+nm, U)
    e = D[:, 0]/D[:, 1]; print("%s: R - V = %.3e of the sound = %.3f E ; the 40 pieces %.3f to %.3f E" % (nm, D[:, 0].sum()/D[:, 1].sum(), D[:, 0].sum()/D[:, 1].sum()/E, e.min()/E, e.max()/E))
