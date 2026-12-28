"change 4: as put_back.py, with rows 2 to 44 as an anchor.   PY -B analysis/jalvinsach-whole/put_back2.py > .../put_back2.txt  (writes shifts.npy)"
import sys; sys.path.insert(0, "analysis/jalvinsach-whole")
from put_back import *
from scipy.ndimage import gaussian_filter as G
def work2(X, known, sd, along, rounds=40, starts=4, seed=0):
    "known: row -> shift, held. Returns the sum of likelihood, shifts, and the mean certainty (posterior by the last 15 rounds)"
    R = X.shape[1]; W = np.exp(-(np.arange(R)[:, None] - np.arange(R)[None]) ** 2 / 2 / sd ** 2); np.fill_diagonal(W, 0); W[W < .01] = 0; FX = np.fft.rfft(X, axis=2); a = X.sum((1, 2)) / X.sum(); P = np.zeros((R, 51)); bt = None
    for st in range(starts):
        g = np.random.default_rng(seed + st); d = g.integers(-25, 26, R)
        for r, v in known.items(): d[r] = v
        Z = gf(np.stack([[np.roll(X[c, r], -d[r]) for r in range(R)] for c in range(3)]), along, axis=2, mode="wrap")
        for k in range(rounds):
            tot = 0; t = max(0., 2.5 * (1 - 1.6 * k / rounds))
            for r in g.permutation(R):
                p = (W[r] @ Z) + 1.5 * a[:, None]; p = np.log(p / p.sum(0)); l = np.fft.irfft((np.conj(np.fft.rfft(p, axis=1)) * FX[:, r]).sum(0), 1000)[S % 1000]; m = int((l + max(t, 1. if k >= rounds - 15 else 0) * g.gumbel(size=51)).argmax()) if r not in known else int(known[r] + 25)
                tot += l[m]
                if k >= rounds - 15: q = np.exp(l - l.max()); P[r] += q / q.sum()
                if S[m] != d[r]: d[r] = S[m]; Z[:, r] = gf(np.roll(X[:, r], -d[r], 1), along, axis=1, mode="wrap")
        print(f"      beginning {st + 1}: likelihood {tot:.0f}", flush=True)
    P /= P.sum(1, keepdims=True); e = S[P.argmax(1)]; e[X.sum((0, 2)) == 0] = 0      # empty rows (grid rows): not known
    for r, v in known.items(): e[r] = v
    return e, P
if __name__ == "__main__":
    d0 = np.load("analysis/jalvinsach-whole/put_back.npy"); Y = np.stack([[np.roll(X[c, r], -d0[r]) for r in range(249)] for c in range(3)]); P = G(Y, (0, 6, 4), mode=("nearest", "nearest", "wrap")); P /= P.sum(0); g = np.random.default_rng(6)
    t = g.integers(-25, 26, 249); t[:43] = s0; Q = np.stack([[np.roll(P[c, r], t[r]) for r in range(249)] for c in range(3)]); u = g.random((249, 1000)); N = np.stack([u < Q[0], (u >= Q[0]) & (u < Q[0] + Q[1]), u >= Q[0] + Q[1]]) * use; best = None
    for sd, al in ((4, 3), (4, 6), (6, 4), (10, 4), (10, 6)):
        print("planted, smoothing", sd, "rows,", al, "pixels"); e, _ = work2(N, {r: int(s0[r]) for r in range(43)}, sd, al, starts=1); h = np.mean(abs(e - t)[43:][use[43:].any(1)] <= 4); print("   rows 45 to 250 within 4 pixels: %.2f, middle error %.0f" % (h, np.median(abs(e - t)[43:]))); best = max(best or (0,), (h, sd, al))
    _, sd, al = best; print("used:", sd, al)
    for k in (0, 1):
        hid = np.array([r for r in range(k, 43, 2) if use[r].any()]); print("rows 2 to 44, every second hidden, from row", k + 2); e, _ = work2(X, {r: int(s0[r]) for r in range(43) if r not in hid}, sd, al, starts=3); er = abs(e[hid] - s0[hid]); print("   within 4 pixels %.2f of %d, middle error %.0f; 1,000 orders at most %.2f, middle %.2f" % ((er <= 4).mean(), len(hid), np.median(er), *(lambda q: (max(q), np.median(q)))([(abs(e[hid] - g.permutation(s0[hid])) <= 4).mean() for _ in range(1000)])))
    e, P = work2(X, {r: int(s0[r]) for r in range(43)}, sd, al); np.savez("analysis/jalvinsach-whole/shifts.npz", s=e, P=P.astype(np.float32)); print("shifts of rows 2 to 250:", e.tolist()); c = P.max(1)[43:]; q = e[43:]
    pm = np.array([P[r, max(0, e[r] + 21):e[r] + 30].sum() for r in range(249)]); print("rows 45 to 250: mean certainty within 4 pixels %.2f; mean of the shifts %.1f, spread %.1f; likeness to the row before %.2f" % (pm[43:].mean(), q.mean(), q.std(), np.corrcoef(q[1:], q[:-1])[0, 1]))
    for a in range(43, 249, 41): print("   rows", a + 2, "to", min(250, a + 42), "mean %.1f" % e[a:a + 41].mean())
