"""Second attempt of CHECKS.txt: the drag toward the neighbors in the list is measured on the first result, undone, and the surface calculated again. Run: python3 again.py WORK NAME KEY FIRST LAST VARIANT      VARIANT: all, hidden (new draw), shuffled, shuffled64
python3 again.py WORK score NAME ...      writes the marks"""
import closed as cl
from closed import *
from score import agreed, fits, surface
W = pathlib.Path(sys.argv[1]); LAG = (-2, -1, 1, 2)
def hide2(T):
    r = np.random.default_rng(8); run = np.zeros(T, bool); c = r.permutation(T // 100)[:round(T * .05 / 100)] * 100; run[(c[:, None] + np.arange(100)).ravel()] = True; one = np.zeros(T, bool); one[r.permutation(np.where(~run)[0])[:round(T * .05)]] = True; return one, run
cl.hide = hide2
def path(name, key, variant, s): return W / "runs" / f"{name}-{key}-{variant}-{s}.npz"
def neighbors(e, own, m, blank):
    """places of the four neighbors: their edges, else their received middles, else nothing"""
    T = len(m); q = np.where((own >= 0)[:, None], e, np.where(blank[:, None], np.nan, m)); out = np.full((T, 4, 3), np.nan)
    for j, s in enumerate(LAG): i = np.arange(max(0, -s), min(T, T - s)); out[i, j] = q[i + s]
    return out
def drag(g, u, blank, own, wd):
    """for each corner a matrix from the steps to the four neighbors (12) to the shift (3), by least squares on placed squares with colors"""
    e = g.middle(np.maximum(own, 0)); w = own >= 0; Q = neighbors(e, own, u.mean(1), blank); F = Q - e[:, None]; far = np.linalg.norm(np.nan_to_num(F), axis=2).max(1) > 12; ok = w & ~blank & ~far & np.isfinite(F).all((1, 2)); i = np.where(ok)[0]; B = g.E[own[i], 1:][:, None] + OFF[g.E[own[i], 0], wd[i]] + .5; X = F[i].reshape(len(i), 12); D = B - B.mean(1, keepdims=True); A = []
    for c in range(4): Z = np.c_[X, D[:, c], np.ones(len(i))]; A.append(np.linalg.lstsq(Z, u[i, c] - e[i], rcond=None)[0][:12])
    return np.stack(A)                                   # 4 x 12 x 3
def steps(Q, x): F = Q - x[:, None]; F[~np.isfinite(F).all(2)] = 0; F[np.linalg.norm(F, axis=2) > 12] = 0; return F.reshape(len(x), 12)
def undo(g, u, blank, own, A):
    m = u.mean(1); Q = neighbors(g.middle(np.maximum(own, 0)), own, m, blank); M = A.mean(0); x = m.copy()
    for _ in range(12): x = m - steps(Q, x) @ M         # solved by repetition; a square's own place is not used
    F = steps(Q, x); return np.stack([u[:, c] - F @ A[c] for c in range(4)], 1)
def base(name, key, variant):
    v = "hidden" if variant == "hidden" else variant; z = np.load(W / f"{name}.npz"); keep = W / f"cube-{name}-{key}-hidden2.npy"
    if v != "hidden": u, blank, D = load(W, name, key, v)
    else:                                                # the cube of the first draw is not used, it saw the new hidden squares
        X = z[key].astype(float); D = 7 if name == "locus" else 6; one, run = hide2(len(X)); blank = np.isnan(X).any((1, 2)) | one | run
        if not keep.exists(): np.save(keep, cube(X, blank, D)[0])
        u = place(X, np.load(keep), D)
    return u, blank, D, dict(SET, **errors(z, key))
def first(name, key, variant, g, u, blank, st):
    f = path(name, key, variant if variant != "hidden" else "hidden2", 0)
    if not f.exists(): own, wd, ins = solve(g, u, blank, 0, st, say=lambda *a: print(*a, flush=True)); np.savez_compressed(f, own=own.astype(np.int32), wd=wd.astype(np.int8), inside=np.packbits(ins))
    r = np.load(f); return r["own"].astype(int), r["wd"].astype(int)
if __name__ == "__main__" and sys.argv[2] != "score":
    name, key, variant = sys.argv[2], sys.argv[3], sys.argv[6]; u, blank, D, st = base(name, key, variant); g = Grid(D); own, wd = first(name, key, variant, g, u, blank, st); A = drag(g, u, blank, own, wd); M = A.mean(0); print(f"{name} {key} {variant}: drawn toward two before, one before, one after, two after (mean of the three axes): {[round(float(np.trace(M[3*j:3*j+3]) / 3), 3) for j in range(4)]}", flush=True); np.save(W / f"drag-{name}-{key}-{variant}.npy", A); v = undo(g, u, blank, own, A)
    for s in range(int(sys.argv[4]), int(sys.argv[5]) + 1):
        f = path(name, key, "again-" + variant, s)
        if f.exists(): continue
        own, wd, ins = solve(g, v, blank, 100 + s, st, say=lambda *a: print(*a, flush=True)); np.savez_compressed(f, own=own.astype(np.int32), wd=wd.astype(np.int8), inside=np.packbits(ins))
def result(name, key, variant, G):
    runs = [np.load(p) for p in sorted((W / "runs").glob(f"{name}-{key}-again-{variant}-[0-9]*.npz"))]
    if not runs: return None
    u, blank, D, st = base(name, key, variant); g = G[D] if D in G else G.setdefault(D, Grid(D)); own, wd = agreed(runs); f1, _ = first(name, key, variant, g, u, blank, st); A = np.load(W / f"drag-{name}-{key}-{variant}.npy"); v = undo(g, u, blank, own, A); mid = g.middle(np.maximum(own, 0)); F = steps(neighbors(mid, own, np.where(blank[:, None], np.nan, u.mean(1)), blank), mid); v = np.stack([u[:, c] - F @ A[c] for c in range(4)], 1)      # colors less the drag, which follows from the edges of the square and its neighbors
    w, d = fits(g, own, wd, v, blank); _, d0 = fits(g, own, wd, u, blank); n = [len(surface(g, r)) for r in runs]; T = len(u)
    print(f"{name} {key} {variant}: {T} squares, starts {len(runs)}; same edge in all {(own >= 0).mean():.4f}, single starts {min((r['own'] >= 0).mean() for r in runs):.4f} to {max((r['own'] >= 0).mean() for r in runs):.4f}; of these fitting in color {(d < 1).mean():.4f} (drag not undone {(d0 < 1).mean():.4f}), over 1.5 boxes {(d > 1.5).mean():.4f}; closed surface {min(n)} to {max(n)}, surplus {np.median(n) / T - 1:+.4f}", flush=True); return dict(g=g, u=u, v=v, A=A, blank=blank, own=own, wd=wd, runs=runs)
if __name__ == "__main__" and sys.argv[2] == "score":
    G = {}
    for name in sys.argv[3:]:
        a = result(name, "P", "all", G); z = np.load(W / f"{name}.npz")
        if a:
            q = np.where((a["own"] >= 0) & ~a["blank"])[0]; g = a["g"]; out = []
            for s in (0, 1, 5, 50): i = q[q + s < len(a["own"])]; B = g.E[a["own"][i], 1:][:, None] + OFF[g.E[a["own"][i], 0], a["wd"][i]] + .5; out.append(round(float((np.median(np.linalg.norm(a["v"][i + s] - B, axis=2), 1) < 1).mean()), 4))
            print("   list moved by 0, 1, 5, 50: share that fits in color", out)
        if a and "truth" in z: t = z["truth"]; tb = np.unique(g.boxes(t, z["wind"].astype(int))); w = a["own"] >= 0; fb = np.unique(g.boxes(a["own"][w], a["wd"][w])); print(f"   G1 boxes found {np.isin(tb, fb).mean():.4f}, right {np.isin(fb, tb).mean():.4f}; squares on their true edge {(a['own'] == t).mean():.4f} of all")
        h = result(name, "P", "hidden", G)
        if h:
            g = h["g"]; T = len(h["u"]); m = h["u"].mean(1); ok = np.isfinite(m[:, 0]); e = g.middle(np.maximum(h["own"], 0)); hm = np.where(h["blank"][:, None], np.nan, m); Q = neighbors(e, h["own"], hm, h["blank"]); pre = e + steps(Q, e) @ h["A"].mean(0); kept = np.where(~h["blank"])[0]
            for lab, q in zip(("single squares", "runs of 100"), hide2(T)):
                q = np.where(q & ok)[0]; p = h["own"][q] >= 0; r = np.where(p, np.linalg.norm(pre[q] - m[q], axis=1), 99); r0 = np.where(p, np.linalg.norm(e[q] - m[q], axis=1), 99); j = np.searchsorted(kept, q); lo_, hi_ = kept[np.maximum(j - 1, 0)], kept[np.minimum(j, len(kept) - 1)]; near = np.where(q - lo_ <= hi_ - q, lo_, hi_); s1 = (np.linalg.norm(m[near] - m[q], axis=1) <= 1).mean(); s2 = (np.linalg.norm((m[lo_] + m[hi_]) / 2 - m[q], axis=1) <= 1).mean()
                print(f"   M1 {lab}, {len(q)}: predicted {p.mean():.4f}, within one box {(r <= 1).mean():.4f} (without the drag {(r0 <= 1).mean():.4f}); simple guesses {s1:.4f} and {s2:.4f}; misses against the better guess {(r > 1).mean() / (1 - max(s1, s2)):.2f}" + ("" if not a else f"; on the edge of the full calculation {(h['own'][q] == a['own'][q])[a['own'][q] >= 0].mean():.4f}"))
        A, B = result(name, "A", "all", G), result(name, "B", "all", G)
        if A and B: r = [(np.isin(p, q).mean(), np.isin(q, p).mean()) for p, q in ((surface(A["g"], x), surface(B["g"], y)) for x, y in zip(A["runs"], B["runs"]))]; print(f"   M3 halves: squares of one surface that are in the other {np.mean(r, 0).round(4).tolist()}")
        for v in ("shuffled", "shuffled64"): result(name, "P", v, G)
