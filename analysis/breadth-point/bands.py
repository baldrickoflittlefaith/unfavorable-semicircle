"""B4 to B6: closed bands of 16 faces.   nice PYTHON -B analysis/breadth-point/bands.py WORK > analysis/breadth-point/bands.txt"""
import numpy as np, sys; sys.path.insert(0, "analysis/breadth-point"); from list import quads, L
S = 414; W = sys.argv[1] if len(sys.argv) > 1 else "."
def rounds(Q, a):
    """-> bands x 2 x 16 x 3 (side 1-4, side 2-3), each corner averaged over its copies; band j starts at group a + 16 j"""
    m = (len(Q) - a) // 16; q = Q[a:a + m * 16].reshape(m, 16, 4, 3); out = []
    for i, j in ((0, 3), (1, 2)): out.append(np.nanmean(np.stack([q[:, :, i], np.roll(q[:, :, j], 1, 1)]), 0))
    return np.stack(out, 1)
if __name__ == "__main__":
    import warnings; warnings.simplefilter("ignore")
    for v in (1, 0):
        Q = quads(v, S); g = np.fmin(L(Q[:-1, 3] - Q[1:, 0]), 99), np.fmin(L(Q[:-1, 2] - Q[1:, 1]), 99); both = ~np.isnan(L(Q[:-1, 3] - Q[1:, 0]) + L(Q[:-1, 2] - Q[1:, 1])); br = both & (g[0] > 4) & (g[1] > 4); k = np.flatnonzero(br) % 16; c = np.bincount(k, minlength=16); a = (int(c.argmax()) + 1) % 16
        print(f"BREADTH {v}: {br.sum()} breaks; share by place mod 16: {(c / c.sum()).round(3).tolist()}; a band starts at group {a} mod 16")
        def closed(a): m = (len(Q) - a) // 16; f, l = Q[a:a + m * 16:16], Q[a + 15:a + m * 16:16]; x, y = L(f[:, 0] - l[:, 3]), L(f[:, 1] - l[:, 2]); ok = ~np.isnan(x + y); return float(((x <= 3) & (y <= 3))[ok].mean())
        t = [closed((a + d) % 16) for d in range(16)]; print("  first and last face of a band touch:", round(t[0], 3), "| bands started elsewhere, highest", round(max(t[1:]), 3))
        for h in range(4): w = (np.flatnonzero(br) * 4 // len(Q)) == h; print("   quarter", h, "breaks at that place", round(float((k[w] == (a - 1) % 16).mean()), 3))
        R = rounds(Q, a); np.save(f"{W}/rounds-{v}.npy", R); mid = R.mean(2); rad = np.sqrt(((R - mid[:, :, None]) ** 2).sum(-1).mean(-1)); print("  bands", len(R), "| radius of side 1-4 / 2-3, percentiles 5 25 50 75 95:", np.nanpercentile(rad, (5, 25, 50, 75, 95), axis=0).round(1).T.tolist(), "| middles apart", np.nanpercentile(L(mid[:, 0] - mid[:, 1]), (5, 25, 50, 75, 95)).round(1).tolist())
        d = np.sqrt(((R[:, 0] - R[:, 1]) ** 2).sum(-1).mean(-1)); print("  distance between the two sides, corner to corner:", np.nanpercentile(d, (5, 25, 50, 75, 95)).round(1).tolist())
        # same round m bands later. FFT over the start: sum |x|^2 + |y|^2 - 2 x.y(shift)
        big = 0; res = np.zeros((4001, 2, 2, 2)); X = np.nan_to_num(R); Fx = np.fft.fft(X, axis=2); ok = (rad > 8) & ~np.isnan(R).any((2, 3)); E = (X ** 2).sum((2, 3)); best = {}
        for m in range(1, 4001):
            for i in range(2):
                for j in range(2):
                    o = ok[:-m, i] & ok[m:, j]; o[8000:] = False; A, B = Fx[:-m, i][o], Fx[m:, j][o]; e = E[:-m, i][o] + E[m:, j][o]
                    for w, G in enumerate((np.conj(B), B)): z = np.fft.ifft((A * G).sum(-1), axis=1).real; r = (e[:, None] - 2 * z) / 16; res[m, i, j, w] = (r.min(1) < 4).mean()
        np.save(f"{W}/lags-{v}.npy", res); print("  the same round m bands later (sides i, j; way 0 same, 1 turned round): median over m", np.median(res[1:], 0).round(4).tolist())
        q = res[1:].reshape(4000, -1); o = np.argsort(-q.max(1))[:15]; print("   highest:", [(int(x) + 1, [int(y) for y in np.unravel_index(q[x].argmax(), (2, 2, 2))], round(float(q[x].max()), 3)) for x in o], flush=True)
