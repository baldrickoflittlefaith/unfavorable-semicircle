"""Question 3: DIAGONAL's row of sides, laid on every file in nine readings, forward and backward.   PY -B search.py WORK FILES.tsv OUT.tsv [planted]   (torch, graphics card, about 1.5 GB on it)"""
from common import *
import torch, tarfile
G = "cuda"; torch.set_num_threads(1); NB = 1 << 20; Q = 16384; T = [("byte", "u1", 1), ("signed byte", "i1", 1), ("16 low first", "<i2", 2), ("16 high first", ">i2", 2), ("32 bits", "<i4", 4), ("fraction", "<f4", 4), ("24 bits", "i3", 3)]
def pieces(b, k=6):
    c = np.r_[0, np.cumsum(b[1:] != b[:-1])]; s = np.arange(0, len(b) - Q, Q // 2); q = c[np.minimum(s + Q, len(c) - 1)] - c[s]; out = []
    for i in np.argsort(-q):
        if all(abs(s[i] - o) >= Q for o in out): out.append(int(s[i]))
        if len(out) == k: break
    return sorted(out)
def templates(b, st):
    g = np.random.default_rng(3); Z = []
    for a in st:
        p = b[a:a + Q].astype("f4"); m = np.concatenate([p[i * 400:(i + 1) * 400] for i in g.permutation(Q // 400 + 1)])[:Q]; m = np.r_[m, np.zeros(Q - len(m), "f4")]; Z += [p, p[::-1], m, m[::-1]]
    Z = np.array(Z); Z = Z - Z.mean(1, keepdims=True); Z /= np.linalg.norm(Z, axis=1, keepdims=True); return torch.fft.rfft(torch.tensor(Z.copy(), device=G), NB).conj()
def ranks(v):
    if v.itemsize == 1 or v.dtype.kind in "iu" and v.itemsize == 2:
        o = 0 if v.dtype.kind == "u" else 1 << (8 * v.itemsize - 1); x = torch.tensor(v.astype("i4") + o, device=G); h = torch.bincount(x, minlength=1 << (8 * v.itemsize)).double(); c = h.cumsum(0); return (((c - h / 2) / len(v)) ** 4).float()[x.long()]
    x = torch.tensor(v, device=G); s, _ = torch.sort(x); return (((torch.searchsorted(s, x) + torch.searchsorted(s, x, right=True)).float() / 2 / len(v)) ** 4)
def lay(v, F):
    x = ranks(v); n = len(v); X = torch.fft.rfft(x, NB); C = torch.fft.irfft(X * F, NB)[:, :max(1, n - Q + 1)]; d = x.double(); a = torch.nn.functional.pad(d.cumsum(0), (1, 0)); e = torch.nn.functional.pad((d * d).cumsum(0), (1, 0)); m = max(1, n - Q + 1); lo = torch.arange(m, device=G); hi = (lo + Q).clamp(max=n); var = (e[hi] - e[lo]) - (a[hi] - a[lo]) ** 2 / Q; q, i = (C / torch.sqrt(var.float() + 1e-3 * Q)).max(1); return q.cpu().numpy(), i.cpu().numpy()
def one(v, p):                              # share of sides that follow from one threshold
    o = np.argsort(v, kind="stable"); u = v[o]; h = p[o].astype(int); up = h.sum() - np.r_[0, np.cumsum(h)]; right = up + np.r_[0, np.cumsum(1 - h)]; ok = np.r_[True, u[1:] != u[:-1], True]; return right[ok].max() / len(p)
def load(raw, t, w, o):
    raw = raw[o:]; raw = raw[:len(raw) // w * w]
    if t == "i3": a = raw.reshape(-1, 3); return a[:, 0].astype("i4") + 256 * a[:, 1].astype("i4") + 65536 * a[:, 2].view("i1").astype("i4")
    v = np.frombuffer(raw.tobytes(), t); v = v.astype(v.dtype.newbyteorder("=")); return np.nan_to_num(v, nan=0, posinf=0, neginf=0) if t == "<f4" else v
def search(M, b, st, F, limit=.25):
    best = {}; hits = []
    for r, t, w in T:
        for o in range(w):
            for at in range(0, max(1, len(M) - Q * w), (NB - Q) * w):
                raw = np.asarray(M[at:at + NB * w]); v = load(raw, t, w, o)[:NB]
                if len(v) < Q: continue
                q, i = lay(v, F); q = q.reshape(-1, 4); i = i.reshape(-1, 4); z = best.setdefault(r, [0, 0]); z[0] = max(z[0], float(q[:, :2].max())); z[1] = max(z[1], float(q[:, 2:].max()))
                for k in range(len(q)):
                    for d in (0, 1):
                        if q[k, d] > limit: p = b[st[k]:st[k] + Q]; p = p if d == 0 else p[::-1]; x = v[i[k, d]:i[k, d] + Q]; hits.append((r, "forward" if d == 0 else "backward", st[k], at + o + int(i[k, d]) * w, round(float(q[k, d]), 3), round(float(one(x, p)), 4) if len(x) == Q else 0, round(float(max(p.mean(), 1 - p.mean())), 4)))
    return best, hits
def content(path):
    if ".tar." in path:
        for m in (t := tarfile.open(path, "r|*")):
            if m.isfile() and m.size >= 20000: yield np.frombuffer(t.extractfile(m).read(), "u1")
    else: yield np.memmap(path, "u1", "r")
if __name__ == "__main__":
    L = [l.rstrip("\n").split("\t") for l in open(sys.argv[2])]
    if len(sys.argv) > 4:                   # planted: pieces of files, treated as DIAGONAL was, must be found again
        g = np.random.default_rng(5); done = 0
        for num in g.permutation(len(L)):
            kind, tag, size, path = L[num]; size = int(size)
            if size < 2 * N * 2 or kind == "packed" or done == 8: continue
            r, t, w = T[done % 4]; a = int(g.integers(0, size - N * w)) // w * w; M = np.memmap(path, "u1", "r"); b = treat(load(np.asarray(M[a:a + N * w]), t, w, 0)); st = pieces(b); best, hits = search(M, b, st, templates(b, st))
            right = [h for h in hits if h[0] == r and h[1] == "forward" and abs(h[3] - a - h[2] * w) <= 3 * w]; print("planted from a %s file, %s, %.1f%% high, %d changes: %d of 6 pieces found at the right place, likeness %s, sides that follow from one threshold %s; hits elsewhere %d; highest of mixed pieces %.3f" % (kind, r, 100 * b.mean(), (b[1:] != b[:-1]).sum(), len(right), [h[4] for h in right], [h[5] for h in right], len(hits) - len(right), max(v[1] for v in best.values())), flush=True); done += 1
        sys.exit()
    b = diagonal(); st = pieces(b); F = templates(b, st); print("pieces from", st, "changes", [(b[a + 1:a + Q] != b[a:a + Q - 1]).sum() for a in st], flush=True); o = open(sys.argv[3], "w")
    for num, (kind, tag, size, path) in enumerate(L):
        tot = 0; best = {}; hits = []
        for M in content(path):
            z, h = search(M, b, st, F); tot += len(M); hits += h
            for r in z: y = best.setdefault(r, [0, 0]); y[0] = max(y[0], z[r][0]); y[1] = max(y[1], z[r][1])
        for r in best: o.write("%s\t%s\t%d\t%d\t%s\t%.3f\t%.3f\t%s\n" % (kind, tag, num, tot, r, *best[r], [h[1:] for h in hits if h[0] == r]))
        o.flush()
