"""edge8.py : three, four, five or six values in the loop at the end of CLEAN's right channel? (CHECKS.txt, part 2). ROUND7_TMP = folder with the pulses of round 7 (odd7.py)"""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", "mnat-round7")]
from lib7 import *
from scipy.interpolate import interp1d
u = np.arange((2 * LAG + 1) * PH) / PH - LAG; W = .015; TMP = os.environ["ROUND7_TMP"] + "/"
def kern(tag): P = np.load(TMP + "p100-%s.npz" % tag)["P"]; return interp1d(u, P[:, :-1].T.reshape(-1), bounds_error=False, fill_value=0.)
def design(ker, t, t0, r, N, idx, m):
    """values idx[k] (0..m-1) at t0 + k / r"""
    A = np.zeros((len(t), m)); T_ = (t - t0) * r; lo = max(0, int(T_.min()) - LAG); hi = min(N, int(T_.max()) + LAG + 2)
    for k in range(lo, hi): A[:, idx[k]] += ker(T_ - k)
    return A
def seg(x, a, b, off): t = np.arange(int(a * FS), int(b * FS)) / FS; return t, x[(t * FS).round().astype(int)]
def cross(ker, x, n, a, b):
    """x: sound (0 = 997.3 s); a, b: first and last place of the loop. Returns the misfit at the edge foretold and at the edge fitted, for both directions, and the values"""
    r = n / .012; out = []
    for d in (0, 1):
        E = [seg(x, a, a + W, 0), seg(x, b - W, b, 0)]; F = [[], []]
        for e in (0, 1):
            t, y = E[e]
            for s in np.arange(-1.5, 1.51, .1):                       # start edge: place of value 0; end edge: place of the last value
                if e == 0: A = design(ker, t, a + s / r, r, 35 * n, np.arange(35 * n) % n, n); F[e].append((A, s, 0)); continue
                for N in (35 * n,): A = design(ker, t, b + s / r - (N - 1) / r, r, N, np.arange(N) % n, n); F[e].append((A, s, N))
        best = None
        for A, s, N in F[d]:
            y = E[d][1]; v, *_ = np.linalg.lstsq(A, y, rcond=None); m = np.sqrt(((A @ v - y) ** 2).mean()); best = min(best, (m, s, v), key=lambda q: q[0]) if best else (m, s, v)
        o = 1 - d; y = E[o][1]; g = min(((np.sqrt(((A @ np.roll(best[2], z) - y) ** 2).mean()), s, z) for A, s, N in F[o] for z in range(n)), key=lambda q: q[0]); out.append((g[0], best[0], best[2] + 128, best[1], g[1], g[2]))
    return out
def edges(x):
    """the jump from the text into the loop and the end"""
    return .5795, (np.flatnonzero(abs(x) > 3)[-1] + 1) / FS
if __name__ == "__main__":
    for nn, kd in ((0, "webm"), (0, "mp4"), (1, "webm")):
        ker = kern("%d%s" % (nn, kd)); x = left(video(nn, kd), 997.0, 998.2, 1); y = x[int(.3 * FS):]; print("CLEAN %d %s" % (nn, kd))
        # control A: "...stabilitory...hold" broken off after stabilit, 300 a second
        txt = np.array([ord(c) for c in ("...stabilitory...hold" * 12)[:21 * 12 - 21 + 11]], float) - 128; best = None
        for te in np.arange(.568, .584, .0002):
            for cut in np.arange(.572, .5801, .001):
                t, h = seg(x, cut - W, cut, 0); A = design(ker, t, te - (len(txt) - 1) / 300., 300., len(txt), np.zeros(len(txt), int), 1) if 0 else None
                T_ = (t - te) * 300.; m = np.zeros(len(t))
                for j in range(-LAG, LAG + 1):
                    k = len(txt) - 1 + j
                    if 0 <= k < len(txt): m += txt[k] * ker(T_ - j)
                e = m - h; q = np.sqrt((e ** 2).mean()); best = min(best, (q, te, cut, e), key=lambda z: z[0]) if best else (q, te, cut, e)
        print("  control A: known text at its end, misfit %.2f, last letter at %.4f, last 15 thousandths up to %.4f" % (best[0], 997 + best[1], 997 + best[2]))
        a, b = edges(y); a -= .3; a = a if a > 0 else .2795; print("  loop from %.4f to %.4f" % (997.3 + a, 997.3 + b)); R = {}
        for n in (3, 4, 5, 6):
            c = cross(ker, y, n, a, b); R[n] = max(c[0][0], c[1][0]); print("  %d values: foretold end %.2f, foretold start %.2f (fitted: start %.2f, end %.2f); values from the start %s, from the end %s" % (n, c[0][0], c[1][0], c[0][1], c[1][1], " ".join("%.1f" % v for v in c[0][2]), " ".join("%.1f" % v for v in np.roll(c[1][2], c[1][5]))))
        o = sorted(R, key=R.get); print("  best %d, %.2f times smaller than the next (%d); MARK %s" % (o[0], R[o[1]] / R[o[0]], o[1], "PASSED" if R[o[0]] < 1.5 and R[o[1]] > 1.5 * R[o[0]] else "MISSED"), flush=True)
        if (nn, kd) == (0, "webm"):
            rng = np.random.default_rng(8); hit = {}; res = best[3]
            for n in (3, 4):
                for _ in range(40):
                    v = rng.integers(48, 123, n) - 128.; t = np.arange(len(y)) / FS; z = np.zeros(len(y)); r = n / .012; s = rng.uniform(-.5, .5) / r; N = 35 * n; ed = (t > a - .001) & (t < b)
                    k0 = design(ker, t[ed], a + s, r, N, np.arange(N) % n, n) @ v; z[ed] = k0 + np.resize(np.roll(res, rng.integers(len(res))), ed.sum()); Q = {m: max(c[0] for c in cross(ker, z, m, a, b)) for m in (3, 4, 5, 6)}; w = min(Q, key=Q.get); hit.setdefault(n, []).append(w)
            print("  control B:", {n: "%d of 40 right, chosen %s" % (sum(q == n for q in h), {q: h.count(q) for q in set(h)}) for n, h in hit.items()}, flush=True)
