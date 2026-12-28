"""TEST D. PY pictures.py > pictures.txt (with an argument: only the lists of 400,000 frames or more): is a picture smoother when its blocks of frames are taken out of text order? One row for each picture: the best block, and whether the same picture, put into text order by us, is undone."""
import sys, os, glob, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lib import textorder
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + "/"; g = np.random.default_rng(2)
FR = (1, 10, 24, 25, 30, 50, 60, 100, 128, 200, 250, 256, 300, 360, 400, 500, 512, 600, 720, 750, 900, 1000, 1024, 1200, 1500, 1800, 2000, 2048, 2400, 2500, 3000, 3600, 4096, 5000, 10000)
def rough(p, W):
    a, b = p[:-W], p[W:]; ok = (a[:, 0] >= 0) & (b[:, 0] >= 0); return float(np.abs(a[ok] - b[ok]).mean())
def frames(N, B, order):
    """order[place] = file: gives for every frame of the undone picture its place in the posted one"""
    st = np.concatenate([[0], np.cumsum(np.where(order == order.max(), N - B * (len(order) - 1), B))]); at = np.empty(len(order), int); at[order] = np.arange(len(order))
    return np.concatenate([np.arange(st[k], st[k + 1]) for k in at])
def blocks(N, W):
    return sorted({f for f in FR if -(-N // f) >= 11} | ({r * W for r in range(1, N // W // 3 + 1) if -(-N // (r * W)) >= 11} if W > 1 else set()))
def scan(p, W, only=None):
    base = rough(p, W); out = []
    for B in blocks(len(p), W) if only is None else [only]:
        n = -(-len(p) // B)
        for first in (0, 1):
            o = textorder(n, first)
            if (o == np.arange(n)).all(): continue
            r = rough(p[frames(len(p), B, o)], W) / base; out.append((r, B, first, n))
    return sorted(out)
def rand(p, W, B, n, k=20): b = rough(p, W); return min(rough(p[frames(len(p), B, g.permutation(n))], W) / b for _ in range(k))
def plant(p, W, B, first):
    n = -(-len(p) // B); f = frames(len(p), B, textorder(n, first)); q = np.empty_like(p); q[f] = p; return q
def row(name, p, W):
    s = scan(p, W)
    if not s: print(f"{name}\t{len(p)}\t{W}\tno block length with 11 blocks", flush=True); return
    r, B, first, n = s[0]; lo = rand(p, W, B, n); res = "PASS" if r <= .98 and r < lo else ""
    BB = blocks(len(p), W); pick = sorted({BB[0], BB[len(BB) // 2], BB[-1]} | {b for b in (W, 1000) if b in BB}); seen = []
    for b in pick:
        for f in (0, 1):
            n2 = -(-len(p) // b)
            if (textorder(n2, f) == np.arange(n2)).all(): continue
            q = plant(p, W, b, f); t = [x for x in scan(q, W, b) if x[2] == f][0]; seen.append(f"{b}/{f}:{t[0]:.2f}{'+' if t[0] <= .98 and t[0] < rand(q, W, b, n2, 5) else '-'}")
    print(f"{name}\t{len(p)}\t{W}\t{len(s)}\t{r:.4f}\t{B}\t{first}\t{n}\t{lo:.4f}\t{res}\t{' '.join(seen)}", flush=True)
if __name__ == "__main__":
    if len(sys.argv) < 2: print("picture\tframes\trow\tblocks and countings tried\tbest: roughness undone / as posted\tblock (frames)\tcounted from\tblocks\tlowest of 20 random orders\tmark\tput into text order by us (block/counting: roughness undone / shuffled, + undone at the mark)")
    Z = np.load(P + "analysis/shared-sources/set.npz")
    for k in (Z.files if len(sys.argv) < 2 else []): a = Z[k].astype(np.int16); row(k, a.reshape(-1, 3), a.shape[1])
    seen = set()
    for f in sorted(glob.glob(P + "viewer/composites/one-offs/*.rgb") + glob.glob(P + "viewer/composites/series/*.rgb"), key=os.path.getsize):
        b = open(f, "rb").read()
        if hash(b) in seen or len(b) < 900: continue
        seen.add(hash(b)); 
        if len(sys.argv) > 1 and len(b) < 1200000: continue
        p = np.frombuffer(b, np.uint8).reshape(-1, 3).astype(np.int16)
        if (p == p[0]).all(1).mean() > .98: continue
        row("list " + os.path.basename(f)[:-4], p, 1)
