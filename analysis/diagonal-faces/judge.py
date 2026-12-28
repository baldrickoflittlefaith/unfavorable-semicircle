"""Faces found and hidden leads predicted.   WORK=... PYTHON -B judge.py NAME...     from the project folder. NAME: P1.. (made, with truth), R1.. (rivals), S, Q (smaller), diagonal"""
import sys; sys.path.insert(0, "analysis/diagonal-faces"); from path import *
z = np.load(f"{W}/weights.npz"); w = (z["TB"], float(z["free"]), float(z["lead"]))
def meet(A, B): E = (np.abs(A[:, None] - B[None]) <= T4).all(-1); return E       # points against points
def outline(R):
    """sides (start, end) of the triangles R that no other triangle of R shares"""
    a = R.reshape(-1, 3); b = R[:, [1, 2, 0]].reshape(-1, 3); g = np.repeat(np.arange(len(R)), 3); p = (meet(a, b) & meet(b, a) & (g[:, None] != g[None])).any(1); return a[~p], b[~p]
def lies(t, R): a, b = outline(R); return bool((meet(t, b) & meet(t[[1, 2, 0]], a)).any())
def hidden(X, F, seed=1): h = np.zeros(F, bool); h[np.random.default_rng(seed).permutation(F)[:F // 10]] = True; return h
def share(X, F, o, h, d):
    v = [lies(X[f], X[F + o[f + d]:F + o[f + d + 1]]) for f in np.where(h)[0] if 0 <= f + d < F and o[f + d + 1] > o[f + d]]; return np.mean(v), len(v)
def test(X, F, name, say=True, seed=1):
    h = hidden(X, F, seed); t, o = run(X, F, w, h); own, k = share(X, F, o, h, 0); r = np.random.default_rng(9)
    if not say: return own, k
    far = [share(X, F, o, h, d)[0] for d in (10, -10)]; near = [share(X, F, o, h, d) for d in (1, -1)]; nr = sum(a * b for a, b in near) / sum(b for a, b in near); H = np.where(h)[0]; ne = [f for f in H if o[f + 1] > o[f]]
    ld = np.mean([any(lies(X[f], X[f + d][None]) for d in (1, -1) if 0 <= f + d < F) for f in ne]); de = np.mean([lies(X[g], X[F + o[f]:F + o[f + 1]]) for _ in range(20) for f, g in zip(ne, r.permutation(ne))])
    n = len(X) - F; back = test(np.concatenate([X[:F], X[F:][::-1]]), F, name, False)[0]; q = np.array_split(np.arange(n), n // 64); sh = [test(np.concatenate([X[:F], X[F:][np.concatenate([q[i] for i in r.permutation(len(q))])]]), F, name, False)[0] for _ in range(3)]
    m = [own >= .6, max(far) <= .2, own >= 1.5 * ld and own >= 1.5 * nr, max([back] + sh) <= .2]; print(f"   hidden leads {len(H)}, with a run {k}: on their run {own:.3f} | run 10 on, 10 before {far[0]:.3f} {far[1]:.3f} | runs next to it {nr:.3f} | lead before or after {ld:.3f} | second pass backward {back:.3f}, shuffled {np.round(sh, 3).tolist()} | dealt out anew {de:.3f} | other seeds {[round(test(X, F, name, False, s)[0], 3) for s in (2, 3)]}"); print("   M1 to M4:", ["met" if x else "MISSED" for x in m], flush=True); return o
if __name__ == "__main__":
    for name in sys.argv[1:]:
        X = load(name); e = np.sort(np.linalg.norm((X - np.roll(X, -1, 1)), axis=2), 1); made = name != "diagonal"; c = np.load(f"{W}/{name}-true.npy")[:0] if made else None
        if made: true = np.load(f"{W}/{name}-true.npy"); F0 = int(np.load(f"{W}/{name}-F.npy")); true = true[:len(X) - F0]; Fs = range(F0 - 8, F0 + 9)
        else: Fs = range(2602, 2619)
        t = {F: run(X, F, w) for F in Fs}; F = max(t, key=lambda k: t[k][0]); o = t[F][1]; print(f"\n{name}: {len(X)} triangles; best F {F}" + (f" (true {F0})" if made else "") + "; sums " + " ".join(f"{k}:{v[0]:.0f}" for k, v in t.items())); l = np.diff(o) + 3; print("   corners of a face, 3, 4, 5 ...:", np.bincount(l)[3:20].tolist(), "more", int((l > 19).sum()))
        if made and name[0] in "PS":
            s = starts(true, F0) + F0; a = o + F; k = min(F, F0); print(f"   faces right {np.mean((a[:k] == s[:k]) & (a[1:k + 1] == s[1:k + 1])):.3f}; triangles of the second pass with the right face {np.mean(np.repeat(np.arange(F), np.diff(o))[max(0, F0 - F):][:9999] == true[max(0, F - F0):][:9999]):.3f}")
        test(X, F, name)
