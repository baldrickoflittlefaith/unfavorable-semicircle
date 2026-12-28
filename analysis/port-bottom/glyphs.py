"""Small drawn characters: exact finds of console-font glyphs, and the reading by eye 5T11SS51. See CHECKS.txt, 3 and A3.
    python3 glyphs.py PORT.npy set.npz > glyphs.txt"""
import glob, gzip, string, sys
import numpy as np
from read_bits_ways import ways
port = np.load(sys.argv[1]).astype(int); Z = np.load(sys.argv[2]); CH = string.ascii_letters + string.digits
def font(path):
    b = gzip.open(path).read()
    if b[:2] == b"\x36\x04": h, w, o = b[3], 8, 4
    elif b[:4] == b"\x72\xb5\x4a\x86":
        o, _, n, _, h, w = np.frombuffer(b[8:32], "<u4").tolist()
        if n < 128: return None
    elif len(b) in (2048, 3584, 4096): h, w, o = len(b) // 256, 8, 0
    else: return None
    if h > 16: return None
    B = (w + 7) // 8; q = np.frombuffer(b, np.uint8, 128 * h * B, o).reshape(128, h, B)
    q = np.unpackbits(q, axis=2)[:, :, :w].astype(bool); g = {}
    for c in CH:
        a = q[ord(c)]
        if a.any(): r = np.where(a.any(1))[0]; k = np.where(a.any(0))[0]; g[c] = a[r[0]:r[-1]+1, k[0]:k[-1]+1]
    return g
F = {}; bad = 0
for f in sorted(glob.glob("/usr/share/kbd/consolefonts/*.gz")):
    g = font(f)
    if g: F[f.split("/")[-1]] = g
    else: bad += 1
G = {}
for n, g in F.items():
    for c, a in g.items():
        if a.shape[0] >= 5 and a.shape[1] <= 16: G.setdefault((a.shape, a.tobytes()), [a, c, n])
print(f"{len(F)} fonts read, {bad} files left out (cells over 16 high or another format); {len(G)} different glyphs 5 or more rows high")
def finds(ink):
    p = np.pad(ink, 1).astype(np.int64); out = []; code = {}
    for (sh, _), (a, c, n) in G.items():
        h, w = sh[0] + 2, sh[1] + 2
        if h > p.shape[0] or w > p.shape[1]: continue
        if w not in code: code[w] = sum(p[:, i:p.shape[1] - w + 1 + i] << i for i in range(w))
        k = (np.pad(a, 1).astype(np.int64) << np.arange(w)).sum(1); C = code[w]; N = C.shape[0] - h + 1; ok = C[1:1+N] == k[1]
        for i in range(h):
            if not ok.any(): break
            ok = ok & (C[i:i+N] == k[i])
        out += [(int(r), int(q), sh[0], sh[1], c, n) for r, q in zip(*np.where(ok))]
    return out
hit = sum((3, 4) in {f[:2] for f in finds(np.pad(a, ((3, 4), (4, 5))))} for a, *_ in G.values())
print(f"check of the finder: {hit} of {len(G)} glyphs found at their own place on an empty field")
def stat(L): return len({(r, c) for r, c, *_ in L}), max([h * w for _, _, h, w, *_ in L], default=0)
names = ["V1", "V1 reversed", "V4", "V6"]
def inks(p): W = ways(p); return [W[0], ~W[0], W[3], W[5]]
I = inks(port); O = {}
for nm in Z.files:
    if nm != "PORT" and Z[nm].shape[0] >= 12:
        for c in range(0, max(1, Z[nm].shape[1] - 63), 332):
            for i, k in enumerate(inks(Z[nm].astype(int)[:, c:c+332])): O.setdefault(i, []).append(stat([f for f in finds(k[-13:]) if f[0] >= 1]))
for i, nm in enumerate(names):
    L = finds(I[i]); inb = lambda s: [f for f in L if f[0] >= s and f[0] + f[2] <= s + 12]
    b = inb(320); ctl = np.array([stat(inb(s)) for s in range(1, 309, 12)]); o = np.array(O[i])
    print(f"{nm}: last 12 rows T1 {stat(b)[0]}, T2 {stat(b)[1]}; {len(ctl)} other bands of PORT: T1 mean {ctl[:,0].mean():.2f}, largest {ctl[:,0].max()}, T2 largest {ctl[:,1].max()}; {len(o)} pieces of other pictures: T1 largest {o[:,0].max()}, T2 largest {o[:,1].max()}")
    for f in b[:20]: print("    row %d column %d, %d x %d, %s (%s)" % f)
print("\nTHE READING BY EYE, 5T11SS51, in the V6 ink of rows 327 to 331, columns 0 to 63")
ink = I[3][327:332, :64]; rng = np.random.default_rng(1); CD = string.ascii_uppercase + string.digits; seen = set()
def fit(a):
    w = a.shape[1]; x = np.stack([ink[:, i:i+w].ravel() for i in range(65 - w)]).astype(float); y = a.ravel().astype(float)
    x -= x.mean(1)[:, None]; y = y - y.mean(); d = np.sqrt((x**2).sum(1) * (y**2).sum()); return np.divide(x @ y, d, out=np.zeros(len(x)), where=d > 0)
def best(s, fits, wid):
    D = np.zeros(65)                                    # D[e]: best sum with everything so far left of column e
    for c in s:
        N = np.full(65, -99.0); f = fits[c]; w = wid[c]; N[w:w+len(f)] = D[:len(f)] + f; D = np.maximum.accumulate(N)
    return D[-1]
for n, g in F.items():
    g = {c: a for c, a in g.items() if c in CD and a.shape[0] == 5}
    if not set("5T1S") <= set(g): continue
    key = b"".join(g[c].tobytes() + bytes(g[c].shape) for c in sorted(g))
    if key in seen: continue
    seen.add(key); fits = {c: fit(a) for c, a in g.items()}; wid = {c: a.shape[1] for c, a in g.items()}
    if sum(wid[c] for c in "5T11SS51") > 64: print(f"  {n}: too wide"); continue
    me = best("5T11SS51", fits, wid); R = []
    while len(R) < 2000:
        a, t, o, s = rng.choice(sorted(g), 4, replace=False)
        if (a, t, o, s) != tuple("5T1S"): R.append(best([a, t, o, o, s, s, a, o], fits, wid))
    R = np.array(R); print(f"  {n} ({len(g)} capitals and digits 5 high): {me:.2f} of 8; other strings mean {R.mean():.2f}, largest {R.max():.2f}; {(R >= me).mean():.1%} fit as well or better")
if not seen: print("  no font has these four characters 5 rows high")
