"""Other rectangles in which the marks stop, as over HARVEST's four letters.   PY -B analysis/verdana-search/boxes.py > analysis/verdana-search/boxes.txt"""
import sys; sys.path.insert(0, "analysis/verdana-search")
from scan import *
HS, WS = (7, 9, 12, 16, 24, 32), (4, 6, 8, 11, 16, 24, 32, 48, 60)
def lit(t):
    "pixels that differ from the commonest colour by over 25 in any channel; None if that colour (within 8) has under 20% of the picture"
    m = torch.isfinite(t[..., 0]); q = (t[m] // 8).long(); k, n = (q[:, 0] * 1024 + q[:, 1] * 32 + q[:, 2]).unique(return_counts=True); k = int(k[n.argmax()]); c = torch.tensor([k // 1024, k // 32 % 32, k % 32], device=dev) * 8. + 4; d = (t - c).abs().amax(2); s = float((d[m] <= 12).float().mean()); return ((d > 25) & m, m, s) if s >= .2 else (None, m, s)
def best(L, M, keep=5):
    out = []
    for tr in (0, 1):
        l, m = (L.T, M.T) if tr else (L, M); h, w = l.shape; I = F.pad(l.double().cumsum(0).cumsum(1), (1, 0, 1, 0)); J = F.pad(m.double().cumsum(0).cumsum(1), (1, 0, 1, 0)); bx = lambda I, a, b: I[a:, b:] - I[:-a, b:] - I[a:, :-b] + I[:-a, :-b]
        for a in HS:
            for b in WS:
                if a >= h or 3 * b >= w: continue
                q, n = bx(I, a, b), bx(J, a, b); full = n >= .99 * a * b; p = q / (a * b); s = torch.minimum(p[:, :-2 * b], p[:, 2 * b:]).clamp(max=.99); s = torch.where((q[:, b:-b] == 0) & full[:, b:-b] & full[:, :-2 * b] & full[:, 2 * b:], -a * b * torch.log1p(-s), 0.)
                for _ in range(3): i = int(s.argmax()); y, x = divmod(i, s.shape[1]); v = float(s[y, x]); out.append((v, y, x + b, y + a, x + 2 * b) if not tr else (v, x + b, y, x + 2 * b, y + a)); s[max(0, y - a):y + a, max(0, x - b):x + b] = 0
    out.sort(reverse=True); o = []
    for q in out:
        if q[0] > 0 and not any(q[1] < u[3] and q[3] > u[1] and q[2] < u[4] and q[4] > u[2] for u in o): o.append(q)
    return o[:keep]
if __name__ == "__main__":
    g = torch.Generator(dev); g.manual_seed(41)
    for l in open(HERE + "pictures.tsv").read().split("\n")[1:]:
        if not l: continue
        n = l.split("\t")[0].replace("/", "-"); t = torch.as_tensor(np.load(f"{WORK}/pics/{n}.npy"), device=dev); L, M, s = lit(t)
        if L is None: print(f"{n}\tno common ground colour ({s:.2f})", flush=True); continue
        c = []
        for k in range(20 if t.numel() < 3e6 else 6): u = (tiles if k % 2 == 0 else scramble)(t, g); q = lit(u)[0]; c.append((best(q, M, 1) or [(0,)])[0][0] if q is not None else 0)
        b = best(L, M); lim = max(max(c), np.log(20 * t.shape[0] * t.shape[1])); print(f"{n}\tground {s:.2f}\tlimit {lim:.0f}\t{'ABOVE' if b and b[0][0] > lim else '-'}\t" + "; ".join("%.0f rows %d-%d columns %d-%d" % (q[0], q[1], q[3], q[2], q[4]) for q in b), flush=True)
