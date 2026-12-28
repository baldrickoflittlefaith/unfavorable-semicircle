"""held.py HULL.npy OUT.npz DIR... : every window of 512 values of the sound against every byte place of every held package, whole files or heads.
The loud parts are compared with the file made as loud. Run: PYTHON -B held.py HULL.npy OUT.npz DIR..."""
from common import *
import struct
x = np.load(sys.argv[1]); out = sys.argv[2]; n = 512; FILES = []
for d in sys.argv[3:]:
    for r, _, fs in os.walk(d): FILES += [r+"/"+f for f in fs if not f.endswith((".json", ".txt", ".npy", ".pkl"))]
WS = []; tag = []
for a, b, g in PARTS:
    W = []
    for q in (0, .25, .5, .75):
        z = read(x, a, b, q); w = z.unfold(0, n, 256); W.append(w); tag += [(g, a+i*256/R, q, 0) for i in range(len(w))]
        w = z.flip(0).unfold(0, n, 256); W.append(w); tag += [(g, a+i*256/R, q, 1) for i in range(len(w))]
    WS.append((g, torch.cat(W)))
P = [s for s in range(3)]; tag = np.array(tag); best = []; pos = []; names = []; vers = []; k = torch.arange(-24, 25, device=dev, dtype=torch.float32); h = kern(k, .955, 60)
# control: the fire effect in the same way is done by feeding a played file as HULL.npy
for i, f in enumerate(sorted(FILES)):
    try: b = np.fromfile(f, "u1")
    except OSError: continue
    if len(b) <= n+8 or b[:4].tobytes() != b"\xc1\x83\x2a\x9e": continue
    t = torch.tensor(b, device=dev).float(); t = torch.nn.functional.conv1d(t[None, None], h[None, None], padding=24)[0, 0]; B = []; Q = []
    for g, W in WS:
        m, p = ncc(W, ((t-128)*g+128).clamp(0, 255)); B.append(m); Q.append(p)
    best.append(torch.cat(B).cpu().numpy().astype("f2")); pos.append(torch.cat(Q).cpu().numpy().astype("i4")); names.append(os.path.basename(f)); vers.append(struct.unpack_from("<i", b, 12)[0])
    if i % 2000 == 0: print(i, len(FILES), flush=True)
np.savez_compressed(out, best=np.array(best), pos=np.array(pos), names=np.array(names), vers=np.array(vers), tag=tag)
