"""Q1, test f: does BREADTH (or a stretch of it) draw STEM's points in the same order, at any speed, forwards or backwards?
nice PYTHON -B analysis/turned-shapes/order.py > analysis/turned-shapes/order.txt; the same with the word bar > order_bar.txt      (after breadth_groups.py and stem_squares.py)"""
import sys; sys.path.insert(0, "analysis/turned-shapes"); from common import *
S = np.load("analysis/turned-shapes/stem-squares.npy")[:, :3] / 100.
def fill(x):
    i = np.arange(len(x)); ok = ~np.isnan(x[:, 0]); return np.stack([np.interp(i, i[ok], x[ok, k]) for k in range(3)], 1).astype(np.float32)
G = np.concatenate([np.load(f"{TMP}/breadth-{v}-groups.npy")[:-1] for v in (0, 1)]); B = fill(np.nanmean(np.where(np.isnan(G), np.nan, G)[:, [0, 1, 3, 4]], 1)); print("BREADTH groups", len(B))
def smooth(x, k):
    if k < 2: return x
    c = np.cumsum(np.r_[np.zeros((1, 3)), x], 0); return np.r_[c[k:] - c[:-k], np.repeat((c[-1:] - c[-k - 1:-k]), k - 1, 0)] / k
def search(A, T, name, parts=(400,), null=False):
    """A resampled to `steps` places; T resampled at each speed so that one step is one place"""
    out = []
    for steps in parts:
        k = max(1, len(A) // steps); a = smooth(A, k)[np.linspace(0, len(A) - k, steps).astype(int)]; r = np.random.default_rng(0); i, j = r.integers(0, steps, (2, 500)); g = np.abs(i - j) > 2; i, j = i[g], j[g]; d = np.linalg.norm(a[i] - a[j], axis=1)
        for z in np.exp(np.arange(np.log(1 / 8), np.log(8), 1.0 / steps)):
            st = z * len(A) / steps
            if st < .5 or len(T) / st < steps * 1.02: continue
            q = (np.arange(0, len(T) - max(1, int(st)), st)).astype(int); t = smooth(T, max(1, int(st)))[q].astype(np.float32)
            for back in (0, 1):
                u = t[::-1].copy() if back else t; v = scan(u, i, j, d, len(u) - steps); b = int(v.argmax()); out.append((float(v[b]), float(z), back, int(q[len(q) - b - steps] if back else q[b]), steps, u[b:b + steps], a))
    out.sort(key=lambda x: -x[0]); best = out[0]; f = fit(best[6], best[5], block=max(5, best[4] // 20)); print(f"{name}: best agreement of distances {best[0]:.3f} at speed {best[1]:.3f}, {'backwards' if best[2] else 'forwards'}, place {best[3]}; held-out share of a turn {f['held']:.3f}; next speeds {[round(o[0], 3) for o in out[1:200:40]]}; middle of all speeds {np.median([o[0] for o in out]):.3f}", flush=True); return best[0]
D = dict(A=(11230, 13260), B=(13440, 15540), C=(15600, 16880), D=(17060, 19110), E=(19200, 21380), F=(23600, 25680))
P = raw("one-offs/stem"); k = P[:len(P) // 6 * 6].reshape(-1, 6, 3).mean(1)
W = {"whole round": (0, len(S)), "lump part": (7, 11000), "discs": (11230, 25680), "ball": (29000, 49000), **{"disc " + a: b for a, b in D.items()}}
if len(sys.argv) < 2:
    print("CONTROL: STEM's round 1 against STEM's later rounds, as sent"); T = k[49032 + 1000:]
    search(S, T, "  whole round"); search(S[D["D"][0]:D["D"][1]], T, "  disc D")
    print("STEM AGAINST BREADTH"); R = {n: search(S[a:b], B, "  " + n) for n, (a, b) in W.items()}
    sys.exit()
print("THE SAME AGAINST SHAPES IT CANNOT BE (LOCUS 0, DUAL 0-9, MOTH 48), for the bar")
for nm, T in (("LOCUS 0", raw("series/locus-0").reshape(-1, 3)[: 786150].reshape(-1, 6, 3).mean(1)), ("DUAL", np.concatenate([raw(f"series/dual-{i}")[::3] for i in range(10)])), ("MOTH 48", raw("series/moth-48")[:999996].reshape(-1, 6, 3).mean(1))):
    for n in ("whole round", "discs", "ball", "disc B", "disc D"): a, b = W[n]; search(S[a:b], T.astype(np.float32), f"  {n} in {nm}")
