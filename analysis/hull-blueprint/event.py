"""event.py HULL.npy HEADS : the box of an event as genuine files hold it, round the sentence "This node is disabled ...", laid on the second piece (clock -0.43, loudness 2.85); by version.
Run: PYTHON -B event.py HULL.npy HEADS"""
from common import *; import struct, collections, re
x = np.load(sys.argv[1]); H = sys.argv[2]; X = b"This node is disabled and will not be called.\nDrag off pins to build functionality.\0"; T = collections.defaultdict(set); E = collections.Counter(); _ = 0
for f in sorted(os.listdir(H)):
    if "." in f: continue
    b = open(H+"/"+f, "rb").read()
    if b[:4] != b"\xc1\x83\x2a\x9e": continue
    v = struct.unpack_from("<i", b, 12)[0]
    for m in re.finditer(re.escape(X), b):
        w = b[m.start()-420:m.start()+len(X)+180]
        if len(w) == 600+len(X): T[v].add(w)
z = read(x, 15.9, 20.33, -.10)   # 27,628.85 values after 0.8 s; the clock of the second piece
for part, lo, hi in (("the sentence alone", 420, 420+len(X)), ("120 bytes before it", 300, 420), ("400 bytes before it", 20, 420), ("160 bytes after it", 420+len(X), 580+len(X)), ("all 640", 20, 580+len(X))):
    print(part+":")
    for v in sorted(T):
        A = torch.tensor(np.array([np.frombuffer(s, "u1") for s in sorted(T[v])]).astype("f4"), device=dev); m = model(A, 2.85)[:, lo:hi]; best = []
        full = z.unfold(0, m.shape[1], 1); e = torch.cat([(((full**2).sum(1)[None]-2*w@full.T+(w**2).sum(1)[:, None])/m.shape[1]).clamp(min=0).sqrt() for w in m.split(100)]); r = []
        for t in (18.27, 18.482): c = int((t-15.9)*R)-420+lo; q = e[:, max(0, c-60):c+60]; r.append("%.1f (likeness %.3f)" % (q.min().item(), max(np.corrcoef(full[max(0, c-60)+int(j)].cpu(), m[int(i)].cpu())[0, 1] for i, j in [divmod(int(q.argmin()), q.shape[1])])))
        print("   version %d, %3d records: misfit %s" % (v, len(A), ", ".join(r)))
