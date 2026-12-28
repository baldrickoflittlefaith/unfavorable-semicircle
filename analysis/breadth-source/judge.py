"""The marks of stages A2 and B.   nice TORCH -B analysis/breadth-source/judge.py WORK > analysis/breadth-source/result.txt   (after cuts.py and exact.py)"""
import json; from cuts import *
z = np.load(W + "/cuts.npz"); r, I = z["r"], z["info"]; T = json.load(open(W + "/truth2.json")); LS = np.array([l["kind"] == "l" for l in L]); CH = ["red", "green", "blue", "brightness"]; WAY = ["as it is", "mirrored", "upside down", "turned"]; SIZE.append("rows of 1,024")
nm = lambda i: f"{L[i]['number']} {L[i]['group']}: {L[i]['name']}"; load = lambda i: np.load(f"{W}/c/{L[i]['number']}.npy")
def place(q): k, c, f, y, x, s = q; return f"{SIZE[k]}, {CH[c // NQ]}, cut {c % NQ}{', inverted' if s < 0 else ''}, {WAY[f]}, row {y}, column {x}"
def strip(i, q):
    """the strip as BREADTH would hold it, 3 x 128 x 1,024, and which of its places exist"""
    k, _, f, y, x, _ = q; a = load(i)
    if LS[i]: v = np.pad(a, ((131072, 131072), (0, 0)))[x + 131072:x + 262144].reshape(128, 1024, 3); g = np.pad(np.ones(len(a)), 131072)[x + 131072:x + 262144].reshape(128, 1024) > 0; v = torch.tensor(v, device=D).permute(2, 0, 1).float(); g = torch.tensor(g, device=D)
    else: v = dict(sizes(a))[k][:, y:y + 128, x:x + 1024]; g = torch.ones(v.shape[1:], dtype=torch.bool, device=D)
    fl = [d for d, t in ((-1, 1), (-2, 2)) if f & t]; return (torch.flip(v, fl), torch.flip(g, fl)) if fl else (v, g)
def halves(i, m):
    """place, channel and cut chosen on one half of the 1,024 columns -> score of the same in the other half"""
    out = []; a = load(i)
    for h in (0, 1):
        A = M[m:m + 1].clone(); B = M[m].clone(); lo, hi = slice(0, 512), slice(512, 1024); A[:, :, lo if h else hi] = 1; B[:, hi if h else lo] = 1; best = (-1,)
        for k, x in ([(4, torch.tensor(a, device=D).T.float())] if LS[i] else sizes(a)):
            b, q = Cuts(A, bool(LS[i])).run(x)
            if b[0].item() > best[0]: best = (b[0].item(), [k] + q[0].tolist(), x)
        _, q, x = best; R = torch.cat([x, (x * LUM.reshape(3, *[1] * (x.dim() - 1))).sum(0, keepdim=True)]); c = cut(R)[q[1] // NQ, q[1] % NQ]; v, g = strip(i, q); v = torch.cat([v, (v * LUM[:, None, None]).sum(0, keepdim=True)])[q[1] // NQ] > c; ok = g & (B != 1); t = torch.stack([v[ok].float(), (B[ok] == 2).float()]); out.append(round(float(torch.corrcoef(t)[0, 1].nan_to_num(0)) * q[5], 2) if ok.sum() > 50 else None)
    return out
def copy(i, q, i0, q0): a, b = ((strip(*u)[0] * LUM[:, None, None]).sum(0) for u in ((i, q), (i0, q0))); return abs(float(torch.corrcoef(torch.stack([a.flatten(), b.flatten()]))[0, 1].nan_to_num(0))) > .95
print("STAGE A2"); lims = {}
for n, g in (("pictures", ~LS), ("lists", LS)):
    q = np.flatnonzero(g & (r[:, 0] >= 0)); o = q[np.argsort(-r[q, 0])]; c = r[q, 1:25].max(0); lims[n] = c.max() + .02; print(f"{n}: {len(q)} compared. BREADTH's best {r[o[0], 0]:.3f}; best of each of 24 shifted searches: lowest {c.min():.3f}, middle {np.median(c):.3f}, highest {c.max():.3f}; {(c >= r[o[0], 0]).sum()} of 24 are as high. Mark {lims[n]:.3f}: {'MET' if r[o[0], 0] >= lims[n] else 'NOT MET'}")
    for i in o[:8]: print(f"   {r[i, 0]:.3f}", nm(i), "|", place(I[i, 0]), "| halves", halves(i, 0), "| rank among its own shifted scores", 1 + int((r[i, 1:25] >= r[i, 0]).sum()), "of 25")
kinds = lambda e: {g: round(float(e[[i for i in range(len(L)) if L[i]["group"] == g]].max()), 3) for g in sorted({l["group"] for l in L})}; print("   best of each kind:", kinds(r[:, 0]))
print("CONTROLS OF A2: rank of the true picture among all candidates (copies left out), its score, best other"); first = lead = above = half = 0
for j, t in enumerate(T):
    m = 25 + j; i = int(t["candidate"]); f = t["way"]; q = I[i, m]; q0 = [SIZE.index(t["size"]), 0, f, t["row"], t["column"], 1]; o = [u for u in np.argsort(-r[:, m])[:60] if u != i]; cp = [u for u in o if r[u, m] > .4 and copy(u, I[u, m], i, q0)]; rest = [u for u in range(len(L)) if u != i and u not in cp]; b = rest[int(np.argmax(r[rest, m]))]; rank = 1 + int((r[rest, m] > r[i, m]).sum())
    ok = q[0] == q0[0] and q[2] == f and abs(q[3] - q0[3]) <= 8 and abs(q[4] - q0[4]) <= 8; u = rank == 1 and ok; h = halves(i, m); first += u; lead += u and r[i, m] - r[b, m] >= .02; above += ok and r[i, m] >= lims["pictures"]; half += ok and r[i, m] >= lims["pictures"] and min(h) >= .6
    print(f"   {m} rank {rank}, {r[i, m]:.3f}, {r[b, m]:.3f}, place {'right' if ok else 'wrong'}, halves {h}, copies {len(cp)} | {t['group']}: {t['name'][-45:]}, {t['size']}, areas {t['zero']} {t['one']}")
print(f"   first at the true place {first} of 24; with a lead of 0.02 {lead} (asked 20); above BREADTH's mark for pictures of {lims['pictures']:.3f}: {above}, with both halves too: {half}")
z = np.load(W + "/exact.npz"); e, I = z["e"], z["info"]; o = np.argsort(-e[:, 0]); print(f"STAGE B: {(e[:, 0] > 0).sum()} compared; middle {np.median(e[e[:, 0] > 0, 0]):.4f}. Shifted copy on {(e[:, 1] > 0).sum()}: highest {e[:, 1].max():.4f}, BREADTH on the same {e[e[:, 1] > 0, 0].max():.4f}. Mark 0.10: {'MET' if e[o[0], 0] >= .1 and e[o[0], 0] >= 2 * e[o[1], 0] else 'NOT MET'}")
for i in o[:12]: k, c, d, f, y, x = I[i, 0]; print(f"   {e[i, 0]:.4f}", nm(i), "|", SIZE[k], CH[c], f"darkened by 1/{1.098 ** d:.1f}", WAY[f], "row", y, "column", x)
print("   shifted copy, highest:", [(round(float(e[i, 1]), 4), nm(i)[-60:]) for i in np.argsort(-e[:, 1])[:5]]); print("   best of each kind:", {g: round(float(e[[i for i in range(len(L)) if L[i]["group"] == g], 0].max()), 4) for g in sorted({l["group"] for l in L})})
