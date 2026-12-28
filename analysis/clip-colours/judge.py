"""python -B judge.py DATA.npz[,MORE.npz] [MADE.npz] [each]      tables of steps A to F. T comes from MADE.npz (constants) if given, else 1.0."""
import sys, numpy as np
def load(f):
    Z = [np.load(g) for g in f.split(",")]; S, N, F, L, A = (np.concatenate([z[k] for z in Z]) for k in "SNFLA"); return S, N, F, L, np.cumsum(L) - L, A
def steps(a): return np.abs(np.diff(a[:, :3], axis=0)).max(1)                       # step k: from frame k to k + 1
def limit(f):
    S, N, F, L, b, A = load(f); v = [steps(A[b[i]:b[i] + L[i]]) for i in range(len(S)) if S[i].startswith("const")]; c = np.concatenate(v); return max(1., float(np.percentile(c, 99.9))), np.percentile(c, [50, 99, 99.9, 100]), len(v)
def beat(C):                                                                      # C: list of arrays of frame numbers at which the colour changed
    c = np.concatenate(C) if C else np.zeros(0, int); best = (0, 0, 0.)
    if len(c) < 20: return best
    for p in range(2, 31):
        h = np.bincount(c % p, minlength=p) / len(c)
        if h.max() >= .9: best = (p, int(h.argmax()), float(h.max()))
    return best
def table(f, T, each=False):
    S, N, F, L, b, A = load(f); rows = {}
    for s in dict.fromkeys(S):
        I = np.flatnonzero(S == s); C, n, rg, qd, big = [], [], [], [], []
        for i in I:
            a = A[b[i]:b[i] + L[i]]; d = steps(a); c = np.flatnonzero(d > T) + 1; C.append(c); n.append(len(c)); rg.append(np.ptp(a[:, :3], axis=0).max()); q = np.median(a[:, 3:].reshape(-1, 4, 3), 0); qd.append(np.ptp(q, axis=0).max()); big.append(d.max() if len(d) else 0)
        n = np.array(n); p, ph, sh = beat(C); ev = n.sum() / max(1, (L[I] - 1).sum())
        kind = f"every {p}, phase {ph}, {sh:.0%}" if p else "every frame" if ev > .5 else "irregular" if n.sum() >= 20 else "-"
        pl = np.median(np.ceil((L[I] - (ph if ph else p)) / p) + (1 if p else 0)) if p else 0
        rows[s] = dict(I=I, n=n, C=C, p=p)
        print(f"{s:16s} clips {len(I):5d}  frames {int(np.median(L[I])):4d} ({L[I].min()}-{L[I].max()})  with a change {np.mean(n > 0):7.2%} ({(n > 0).sum()})  changes a clip {np.median(n):5.0f} (max {n.max()})  beat: {kind}{f'; places {pl:.0f}' if p else ''}  biggest step median {np.median(big):.2f} 99% {np.percentile(big, 99):.2f} max {max(big):.2f}  range median {np.median(rg):.2f}  quarters median {np.median(qd):.2f} over 2T {np.mean(np.array(qd) > 2 * T):.1%} max {max(qd):.1f}")
        if each: print("     ", [(F[i], int(k)) for i, k in zip(I[n > 0][:25], n[n > 0])])
    return rows
if __name__ == "__main__":
    T = 1.
    if len(sys.argv) > 2: T, v, m = limit(sys.argv[2]); print(f"MADE constants, {m} clips: steps 50% {v[0]:.2f}, 99% {v[1]:.2f}, 99.9% {v[2]:.2f}, most {v[3]:.2f}  ->  T = {T:.2f}")
    table(sys.argv[1], T, "each" in sys.argv)
