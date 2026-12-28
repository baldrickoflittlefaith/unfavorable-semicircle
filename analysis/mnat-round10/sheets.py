"""sheets.py WORK OUTDIR SWEEP.tsv... [blind] : pictures of every frame that passed. For each frame two tiles: the frame with its contrast raised around its middle colour, and what neither neighbour holds (grey = nothing). index.tsv says which tile is which.
blind: 20 test cases made by this project (word or drawing, 20 or 40 levels, laid on frames of videos on the list, coded again) are mixed in by lot; their places are written to blind.tsv, to be opened only after looking."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); from plants import *; from PIL import Image, ImageDraw
D = pathlib.Path(sys.argv[1]); O = pathlib.Path(sys.argv[2]); IN = [a for a in sys.argv[3:] if a != "blind"]; rng = np.random.default_rng(77); INFO = {}
def three(f, t):
    if f not in INFO: INFO[f] = info(f)
    c, W, H, fps, du = INFO[f]; x = cut(f, max(0, t-1.5/fps), 3, W, H); return (x if t > .5/fps else np.concatenate([x[1:2], x[:2]])), W, H   # the first frame has no frame before it
def rgb(x, W, H):
    w, h = (W+1)//2, (H+1)//2; Y = x[:W*H].reshape(H, W).astype(float); U = x[W*H:W*H+w*h].reshape(h, w).astype(float); V = x[W*H+w*h:].reshape(h, w).astype(float); u = np.kron(U, np.ones((2, 2)))[:H, :W]-128; v = np.kron(V, np.ones((2, 2)))[:H, :W]-128; y = 1.164*(Y-16); return np.stack([y+1.793*v, y-.213*u-.533*v, y+2.112*u], 2)
def tiles(x, W, H):
    r = [rgb(q, W, H) for q in x]; r = r+[r[-1]]*(3-len(r)); q = [a-np.median(a.reshape(-1, 3), 0) for a in r]; g = max(8, np.quantile(np.abs(q[1]), .985)); a = 128+q[1]/g*110; d, e = q[1]-q[0], q[1]-q[2]; z = np.where((d > 0) & (e > 0), np.minimum(d, e), np.where((d < 0) & (e < 0), np.maximum(d, e), 0)); g = max(8, np.quantile(np.abs(z), .985)); b = 128+z/g*110
    return [Image.fromarray(np.clip(k, 0, 255).astype("u1")).resize((100, 100), Image.NEAREST) for k in (a, b)]
if __name__ == "__main__":
    O.mkdir(parents=True, exist_ok=True); L = []
    for p in IN:
        for l in open(p):
            v = l.rstrip("\n").split("\t")
            for q in v[6].split(";") if v[6] else []: n, t, k, z, w = q.split(","); L.append((v[0], int(n), float(t), int(k), float(z), NAME[int(w)]))
    B = []
    if "blind" in sys.argv:
        fs = sorted({v[0] for v in L})
        while len(B) < 20:
            f = fs[rng.integers(len(fs))]; c, W, H, fps, du = info(f); t = rng.uniform(0, max(0, du-1-60/fps)); x = cut(f, t, 50, W, H)
            if len(x) < 40: continue
            s = int(rng.integers(2)); l = int(rng.choice([20, 40])); m = [word(W, H), ring()][s]; y = x.copy(); a = y[25, :W*H].reshape(H, W).astype(int); j, i = rng.integers(0, H-m.shape[0]+1), rng.integers(0, W-m.shape[1]+1); b = a[j:j+m.shape[0], i:i+m.shape[1]]; b[m] += round(l*219/255)*(1 if np.median(b[m]) < 126 else -1); y[25, :W*H] = np.clip(a, 0, 255).reshape(-1); o = D/("blind."+("webm" if c[0] == "v" else "mp4")); code(y, W, H, fps, c, size(f, t, 50), o); z = cut(o, 23.5/30, 3, W, H); B.append((f, SH[s], l, z, W, H))
    items = [("v", v) for v in L]+[("b", b) for b in B]; o = np.arange(len(items)); 
    if B:   # order: videos stay together, test cases fall anywhere
        key = np.r_[np.arange(len(L)), rng.uniform(0, len(L), len(B))]; o = np.argsort(key)
    C, R = 8, 10; idx = open(O/"index.tsv", "w"); bl = open(O/"blind.tsv", "w") if B else None; last = None
    for s in range(0, len(o), C*R):
        im = Image.new("RGB", (C*212, R*116), (255, 255, 255)); d = ImageDraw.Draw(im)
        for k, i in enumerate(o[s:s+C*R]):
            kind, v = items[i]; X, Y = k%C*212, k//C*116
            if kind == "v": f, n, t, key, z, w = v; x, W, H = three(f, t); idx.write("%d\t%s\t%d\t%.3f\t%d\t%.2f\t%s\n" % (s+k, f, n, t, key, z, w))
            else: f, sh, l, x, W, H = v; idx.write("%d\t%s\ttest or not: see blind.tsv after looking\n" % (s+k, f)); bl.write("%d\t%s\t%s\t%d\n" % (s+k, f, sh, l))
            for q, a in enumerate(tiles(x, W, H)): im.paste(a, (X+q*102, Y+14))
            nm = pathlib.Path(f).stem.replace("♐", "").replace("⊕", "o").encode("ascii", "ignore").decode().strip(); d.text((X, Y+1), "%d %s" % (s+k, nm[:14]), fill=(0, 0, 0))
        im.save(O/("sheet-%03d.png" % (s//(C*R))))
    print(len(L), "frames,", len(B), "test cases,", (len(o)+C*R-1)//(C*R), "sheets")
