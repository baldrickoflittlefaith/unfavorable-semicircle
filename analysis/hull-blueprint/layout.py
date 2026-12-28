"""layout.py HULL.npy HEADS : the surroundings of the pin "K2Node Target Target" (120 bytes before, 230 after) as genuine files of each version hold them, laid on every place of the sound. Run: PYTHON -B layout.py HULL.npy HEADS"""
from common import *; import re, struct, collections
x = np.load(sys.argv[1]); H = sys.argv[2]; T = collections.defaultdict(set)
for f in sorted(os.listdir(H)):
    if "." in f: continue
    b = open(H+"/"+f, "rb").read()
    if b[:4] != b"\xc1\x83\x2a\x9e": continue
    v = struct.unpack_from("<i", b, 12)[0]
    for m in re.finditer(re.escape(b"\7\0\0\0K2Node\0\7\0\0\0Target\0\7\0\0\0Target\0"), b):
        w = b[m.start()-120:m.start()+230]
        if len(w) == 350 and len(T[v]) < 4000: T[v].add(w)
G = {"4.4 (382, 385)": (382, 385), "4.5 (401)": (401,), "4.6 (413)": (413,), "4.7 (434)": (434,), "4.8 (451)": (451,), "4.9, 4.10 (482)": (482,), "later (490 to 522)": (490, 498, 504, 522)}
out = {}
for name, vs in G.items():
    S = sorted(set().union(*[T[v] for v in vs])); 
    if not S: continue
    A = torch.tensor(np.array([np.frombuffer(s, "u1") for s in S]).astype("f4"), device=dev)
    for part, (a, b, g) in (("first", PARTS[0]), ("last", PARTS[2])):
        q = (.25 if part == "first" else .05); z = read(x, a, b, q); m = model(A, g)[:, 10:-10]; F = z.unfold(0, m.shape[1], 1); e = torch.stack([((F-w)**2).mean(1).sqrt() for w in m.split(1)]) if False else torch.cat([(((F**2).sum(1)[None]-2*w@F.T+(w**2).sum(1)[:, None])/m.shape[1]).clamp(min=0).sqrt() for w in m.split(500)]).amin(0).cpu().numpy(); out[name, part] = e
for part in ("first", "last"):
    ref = np.minimum.reduce([out[k] for k in out if k[1] == part]); pl = []
    for i in np.argsort(ref):
        if ref[i] > (16 if part == "first" else 40): break
        if all(abs(i-j) > 100 for j in pl): pl.append(i)
        if len(pl) == 16: break
    a = PARTS[0 if part == "first" else 2][0]; print(part+" part; misfit in bytes at the places where any version fits; seconds:", " ".join("%.2f" % (a+(i+130)/R) for i in sorted(pl)))
    for name in G:
        if (name, part) in out: print("  %-20s %5d records | " % (name, len(set().union(*[T[v] for v in G[name]])))+" ".join("%5.1f" % out[name, part][i] for i in sorted(pl))+" | best anywhere %.1f" % out[name, part].min())
