"""compose.py HULL.npy HEADS OUT.npz [N] [STEP] : the whole sound in short windows (N values, every STEP) against all Blueprints of versions 401 to 434; the five best places of each window in different files.
Place i of the sound is second 0.8+(i+q)/R; q: the clock of the piece. Run: PYTHON -B compose.py HULL.npy HEADS OUT.npz 128 32 PIECE [401-434]"""
from common import *; import struct
# pieces: A (clock 0, as it is), B (clock -0.43, loudness 2.85), and where they lie over each other each less 128 (the other piece at rest pulls it down)
PIECES = {"A": (.25, .8, 12.14, 1., 0), "B": (-.18, 15.9, 20.33, 2.85, 0), "A2": (.22, 12.15, 15.9, 1., 128), "B2": (-.18, 12.15, 15.9, 2.85, 128)}
x = np.load(sys.argv[1]); H = sys.argv[2]; n = int(sys.argv[4]); step = int(sys.argv[5]); which = sys.argv[6]; q, a, b, g, low = PIECES[which]; lo, hi = (int(a) for a in sys.argv[7].split("-")) if len(sys.argv) > 7 else (401, 434); z = read(x, .8, 20.345, q); N = len(z); sec = lambda i: .8+(i+.25)/R
G = []
i0 = int(np.ceil((a-.8)*R)); i1 = int((b-.8)*R); s = np.arange(i0, min(i1, N)-n+1, step); G.append((g, s, z[torch.tensor(s, device=dev)[:, None]+torch.arange(n, device=dev)]))
S = np.concatenate([s for _, s, _ in G]); K = 5; best = torch.full((len(S), K), -1., device=dev); wf = torch.full((len(S), K), -1, device=dev); wp = torch.zeros((len(S), K), dtype=torch.long, device=dev); F = []
SKIP = set(open(os.environ['SKIP']).read().split()) if 'SKIP' in os.environ else set()   # files left out (those of the played file's own project)
k = torch.arange(-24, 25, device=dev, dtype=torch.float32); h = kern(k, .955, 60)
for f in sorted(os.listdir(H)):
    if "." in f or f in SKIP: continue
    b = np.fromfile(H+"/"+f, "u1")
    if len(b) < 1000 or b[:4].tobytes() != b"\xc1\x83\x2a\x9e" or not lo <= struct.unpack_from("<i", b, 12)[0] <= hi or b.tobytes().find(b"K2Node") < 0: continue
    t = torch.tensor(b, device=dev).float(); t = torch.nn.functional.conv1d(t[None, None], h[None, None], padding=24)[0, 0]; M = []; P = []
    for g, _, w in G: m, p = ncc(w, (((t-128)*g+128).clamp(0, 255)-low).clamp(min=0)); M.append(m); P.append(p)
    m = torch.cat(M); p = torch.cat(P); i = best.argmin(1); r = torch.arange(len(S), device=dev); up = m > best[r, i]; best[r[up], i[up]] = m[up]; wf[r[up], i[up]] = len(F); wp[r[up], i[up]] = p[up]; F.append(f)
o = best.argsort(1, descending=True); np.savez(sys.argv[3], start=S, best=best.gather(1, o).cpu().numpy(), which=wf.gather(1, o).cpu().numpy(), pos=wp.gather(1, o).cpu().numpy(), names=np.array(F), z=z.cpu().numpy(), q=q, g=g, low=low); print("Blueprints", len(F), "windows", len(S))
