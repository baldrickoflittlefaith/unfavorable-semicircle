"""The marks of the first stage A, which failed its control.   nice TORCH -B analysis/breadth-source/judge_first.py WORK > analysis/breadth-source/result-A-first.txt   (after coarse.py)"""
import sys, json; from coarse import *
z = np.load(W + "/coarse.npz"); r, I = z["r"], z["info"]; T = json.load(open(W + "/truth.json")); LS = np.array([l["kind"] == "l" for l in L]); CH = ["red", "green", "blue", "brightness"]; WAY = ["as it is", "mirrored", "upside down", "turned"]; SIZE.append("rows of 1,024")
nm = lambda i: f"{L[i]['number']} {L[i]['group']}: {L[i]['name']}"
def place(q, order=0): k, c, f, y, x, s = q; return f"{SIZE[k]}, {CH[c % 4]}{' (ranks)' if c > 3 else ''}{', inverted' if s < 0 else ''}, {WAY[f]}, row {y}, column {x}"
def halves(i, m):
    """place chosen on one half of the 1,024 columns, order of the areas checked in the other: share of right pairs (Z darker than O)"""
    out = []; a = np.load(f"{W}/c/{L[i]['number']}.npy"); lst = LS[i]
    for h in (0, 1):
        A = M[m:m + 1].clone(); B = A.clone(); s = slice(0, 512) if h else slice(512, 1024); A[:, :, s] = 1; B[:, :, slice(512, 1024) if h else slice(0, 512)] = 1; best = (-1,)
        if min((A == 0).sum(), (A == 2).sum()) < 500 or min((B == 0).sum(), (B == 2).sum()) < 500: out.append(None); continue
        for k, x in ([(4, None)] if lst else sizes(a)):
            b, q = (Lists(A).run(a) if lst else Picture(A).run(x))
            if b[0].item() > best[0]: best = (b[0].item(), k, q[0].tolist(), x)
        _, k, (c, f, y, x0, s), x = best
        if lst: v = np.pad(a, ((131072, 131072), (0, 0)))[x0 + 131072:x0 + 262144].reshape(128, 1024, 3); g = np.pad(np.ones(len(a)), 131072)[x0 + 131072:x0 + 262144].reshape(128, 1024) > 0; v = torch.tensor(v, device=D).permute(2, 0, 1).float()
        else: v = x[:, y:y + 128, x0:x0 + 1024]; g = np.ones(v.shape[1:], bool)
        v = values(v)[c % 4] * s; b = torch.flip(B[0], [d for d, t in ((-1, 1), (-2, 2)) if f & t]) if f else B[0]; g = torch.tensor(g, device=D); p, n = v[(b == 2) & g], v[(b == 0) & g].sort().values
        out.append(round(float((torch.searchsorted(n, p) + torch.searchsorted(n, p, right=True)).float().mean() / 2 / max(len(n), 1)), 3) if len(p) and len(n) else None)
    return out
print("STAGE A")
for n, g in (("pictures", ~LS), ("lists", LS)):
    q = np.flatnonzero(g & (r[:, 0] >= 0)); o = q[np.argsort(-r[q, 0])]; c = r[q, 1:25].max(0); print(f"{n}: {len(q)} compared. BREADTH's best {r[o[0], 0]:.3f}; best of each of 24 shifted searches: lowest {c.min():.3f}, middle {np.median(c):.3f}, highest {c.max():.3f}; {(c >= r[o[0], 0]).sum()} of 24 are as high. Mark {c.max() + .02:.3f}: {'MET' if r[o[0], 0] >= c.max() + .02 else 'NOT MET'}")
    for i in o[:8]: print(f"   {r[i, 0]:.3f}", nm(i), "|", place(I[i, 0]), "| halves", halves(i, 0), "| rank among its own shifted scores", 1 + int((r[i, 1:25] >= r[i, 0]).sum()), "of 25")
print("   best of each kind:", {g: round(float(r[[i for i in range(len(L)) if L[i]["group"] == g], 0].max()), 3) for g in sorted({l["group"] for l in L})})
print("CONTROLS OF A: true picture's place among all candidates, its score, best other"); good = lead = both = 0; lim = r[~LS][:, 1:25].max() + .02
for j, t in enumerate(T):
    m = 25 + j; i = int(t["candidate"]); f = t["way"]; o = np.argsort(-r[:, m]); rank = int(np.flatnonzero(o == i)[0]) + 1; other = r[o[1] if rank == 1 else o[0], m]; k, c, w, y, x, s = I[i, m]; ok = SIZE[k] == t["size"] and w == f and abs(y - t["row"]) <= 8 and abs(x - t["column"]) <= 8; u = rank == 1 and ok; h = halves(i, m); good += u; lead += u and r[i, m] - other >= .02; both += u and r[i, m] >= lim
    print(f"   {m} rank {rank}, {r[i, m]:.3f}, {other:.3f}, place {'right' if ok else 'wrong'}, halves {h} | {t['group']}: {t['name'][-45:]}, {t['size']}, second: {nm(o[1] if rank == 1 else o[0])[-60:]}")
print(f"   first at the true place {good} of 24; with a lead of 0.02 {lead} (asked 20); above BREADTH's mark for pictures of {lim:.3f}: {both}")
