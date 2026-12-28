"""Bands of upright strokes with quiet above and below: a detector without learning (change 6).   nice PY -B analysis/drawn-letters/line.py WORK > analysis/drawn-letters/line.txt      (writes line.tsv)"""
import sys; sys.path.insert(0, "analysis/drawn-letters")
from scan import *
def filled(a):
    "places never shown take the value to their left (then right, then 0)"
    a = a.clone()
    for flip in (0, 1):
        if flip: a = a.flip(-1)
        m = torch.isfinite(a); i = torch.where(m, torch.arange(a.shape[-1], device=a.device), 0).cummax(-1)[0]; a = a.gather(-1, i)
        if flip: a = a.flip(-1)
    return torch.nan_to_num(a)
def bands(a, k):
    "a: 3 x h x w -> for each height of band the map of scores"
    x = filled(shrink(a[None], k)[0]); D = F.pad((x[:, :, 1:] - x[:, :, :-1]).abs().max(0)[0], (0, 1)); out = {}
    for h in (5, 7, 10, 14, 20):
        s = max(8, h); H, V = D.shape
        if V < 12 * s or H < h + 10: continue
        q = lambda b: F.avg_pool2d(D[None, None], (b, s), 1)[0, 0]; m = q(h)[4:-4]; e = q(3); up = e[0:m.shape[0]]; dn = e[h + 5:h + 5 + m.shape[0]]; c = m - torch.maximum(up, dn); n = V - 12 * s + 1; t = torch.stack([c[:, j * s:j * s + n] for j in range(12)]); out[h] = (torch.topk(t, 2, 0, largest=False)[0][1], s)
    return out
if __name__ == "__main__":
    P = pictures(W); rng = torch.Generator(dev); rng.manual_seed(9); o = csv.writer(open(HERE + "line.tsv", "w"), delimiter="\t"); o.writerow("picture reduced position height score limit row0 column0 row1 column1".split())
    for n, (a, fam) in P.items():
        T = torch.from_numpy(a / 255).permute(2, 0, 1).to(dev); h, w = T.shape[1:]; L = {}; B = {}
        for j in range(20 if h * w < 2e6 else 5):
            s = scramble(T, rng, 1)[0]
            for k in (1, 2, 4):
                for r in range(8):
                    for b, (z, _) in bands(turn(s, r), k).items(): L[k, b] = max(L.get((k, b), -1), float(z.max()))
        for k in (1, 2, 4):
            for r in range(8):
                for b, (z, s) in bands(turn(T, r), k).items():
                    i = int(z.argmax()); y, x = divmod(i, z.shape[1]); v = float(z.max()); row = (k, r, b, v, L[k, b], *back(r, k, y + 4, x, h, w, b, 12 * s)); o.writerow([n, *["%.4f" % q if isinstance(q, float) else q for q in row]]); B.setdefault((k, b), []).append(row)
        c = [max(v, key=lambda t: t[3]) for v in B.values()]; c = sorted([t for t in c if t[3] > t[4]], key=lambda t: t[4] - t[3]); print(f"{n:42s} bands above all copies without text: {len(c)} of {len(B)} sizes", *[f"| 1/{t[0]} position {t[1]} height {t[2]} score {t[3]:.3f} (copies {t[4]:.3f}) rows {t[5]}-{t[7]} columns {t[6]}-{t[8]}" for t in c[:3]], flush=True)
