"""Q1, tests a to e: angles, radii, density, order and path, measured inside STEM and inside BREADTH.
nice PYTHON -B analysis/turned-shapes/inside_compare.py > analysis/turned-shapes/inside_compare.txt      (after breadth_groups.py and stem_squares.py)"""
import sys; sys.path.insert(0, "analysis/turned-shapes"); from common import *
np.set_printoptions(linewidth=200, precision=2, suppress=True); L = lambda x: np.linalg.norm(x, axis=-1)
S = np.load("analysis/turned-shapes/stem-squares.npy")[:, :3] / 100.; D = dict(A=(11230, 13260), B=(13440, 15540), C=(15600, 16880), D=(17060, 19110), E=(19200, 21380), F=(23600, 25680))
G = np.concatenate([np.load(f"{TMP}/breadth-{v}-groups.npy")[:-1] for v in (0, 1)]); b = np.where(np.isnan(G[:, 1]), G[:, 3], G[:, 1]); i = np.arange(len(b)); ok = ~np.isnan(b[:, 0]); b = np.stack([np.interp(i, i[ok], b[ok, k]) for k in range(3)], 1)
c = np.median(b[ok], 0); print("BREADTH", len(b), "groups; middle", c); r = L(b - c)
def plane(q):
    m = np.median(q, 0); n = np.linalg.svd(q - m, full_matrices=False)[2][2]
    for _ in range(8): k = np.abs((q - m) @ n) < 4; m = q[k].mean(0); n = np.linalg.svd(q[k] - m, full_matrices=False)[2][2]
    return m, n
P = np.concatenate([raw(f"series/breadth-{v}") for v in (0, 1)]); q = P - c; R = L(q); far = q[R > 60]; N, F = {}, {}
for nm, n0 in (("R=G", (1, -1, 0)), ("G=B", (0, 1, -1)), ("R=B", (1, 0, -1))):
    n = np.array(n0) / 2 ** .5; k = np.abs(far @ n) < 4; m = far[k].mean(0)
    for _ in range(5): n = np.linalg.svd(far[k] - m, full_matrices=False)[2][2]; k = np.abs((far - m) @ n) < 3; m = far[k].mean(0)
    x = P[np.abs((q - m) @ n) < 3]; rr = L((x - c) - m); w = np.abs((far - m) @ n)[k]; N[nm] = n
    # which frames: far from the balls (55-80 or over 95), on the plane
    o = (np.abs((q - m) @ n) < 3) & ((R > 95) | (R > 55) & (R < 78)); f = np.flatnonzero(o); F[nm] = f; print(f"BREADTH disc {nm}: {o.sum()} points clear of the balls, thickness {np.std(((q - m) @ n)[o]):.2f}, middle off by {L(m):.1f}, edge (99th in 100) {np.percentile(R[o], 99):.0f}, frames {f.min()} to {f.max()}, half of them by {int(np.median(f))}; points per 1,000 square levels at 55-65, 65-78, 95-105, 105-115, 115-125:", [round(float(((R[o] >= lo) & (R[o] < hi)).sum() / (np.pi * (hi ** 2 - lo ** 2)) * 1000), 1) for lo, hi in ((55, 65), (65, 78), (95, 105), (105, 115), (115, 125))])
gr = np.ones(3) / 3 ** .5
for nm, n0 in (("R=G", (1, -1, 0)), ("G=B", (0, 1, -1)), ("R=B", (1, 0, -1))):
    n = np.array(n0) / 2 ** .5; k = (np.abs(q @ n) < 3) & ((R > 95) | (R > 55) & (R < 78)); u, v = q[k] @ gr, q[k] @ np.cross(n, gr); a = np.degrees(np.arctan2(v, u)); d = [np.abs((a - t + 180) % 360 - 180) < 15 for t in range(0, 360, 30)]; print(f"BREADTH disc {nm}, reach by direction from the black-white line, every 30 degrees (points in brackets):", [f"{np.percentile(np.hypot(u, v)[x], 98):.0f} ({x.sum()})" if x.sum() > 20 else f"- ({x.sum()})" for x in d], "(78 = nothing seen beyond the inner gap between the balls)")
an = lambda x, y: float(np.degrees(np.arccos(min(1, abs(x @ y))))); k = list(N); print("BREADTH angles between discs:", [round(an(N[x], N[y]), 1) for x in k for y in k if x < y])
h = np.histogram(R, np.arange(0, 130, 2))[0]; dens = h / (4 / 3 * np.pi * np.diff(np.arange(0, 130, 2.) ** 3)); print("BREADTH points per cubic level by distance (steps of 2), x1000:", (dens * 1000).round(1).tolist())
st = L(np.diff(P[:200000], axis=0)); on = np.zeros(len(P), bool); on[np.concatenate(list(F.values()))] = True; f = np.flatnonzero(on[:-7]); print("BREADTH disc points: distance to the point 1, 2, 5, 6 frames on (middle):", [round(float(np.median(L(P[f + s] - P[f]))), 1) for s in (1, 2, 5, 6)])
# STEM
NS, RS = {}, {}
for n, (a, e) in D.items():
    x = S[a:e]; m = np.median(x, 0); v = np.linalg.svd(x - m, full_matrices=False)[2][2]
    for _ in range(8): k = np.abs((x - m) @ v) < 1.5; m = x[k].mean(0); v = np.linalg.svd(x[k] - m, full_matrices=False)[2][2]
    y = x[k] - m; u = np.linalg.svd(y, full_matrices=False)[2][:2]; p = y @ u.T; z = np.linalg.lstsq(np.c_[p, np.ones(len(p))], (p ** 2).sum(1), rcond=None)[0][:2] / 2; p = p - z; rr = L(p); NS[n] = v; RS[n] = np.percentile(rr, 99); ed = np.linspace(0, RS[n], 6); den = np.histogram(rr, ed)[0] / np.diff(ed ** 2); ang = np.degrees(np.arctan2(p[:, 1], p[:, 0])); far = [np.percentile(rr[np.abs((ang - t + 180) % 360 - 180) < 15], 98) for t in range(0, 360, 30)]
    print(f"STEM disc {n}: edge {RS[n]:.1f}, longest over shortest reach by direction {max(far) / min(far):.2f}, density from middle to edge in 5 steps (share of the mean) {(den / den.mean()).round(2)}")
x = list(NS); t = [(a, b_, c_) for a in x for b_ in x for c_ in x if a < b_ < c_]; t.sort(key=lambda t: max(abs(60 - an(NS[p], NS[q])) for p, q in ((t[0], t[1]), (t[1], t[2]), (t[0], t[2])))); print("STEM three discs nearest to three times 60 degrees:", [(y, [round(an(NS[p], NS[q])) for p, q in ((y[0], y[1]), (y[1], y[2]), (y[0], y[2]))]) for y in t[:3]])
x = S[29500:49000]; cb = np.median(x, 0); q = L(x - cb); h = np.histogram(q, np.arange(0, 6.1, .5))[0]; print("STEM ball: middle", cb, "distance 50th, 99th in 100:", np.percentile(q, [50, 99]), "points per cubic level by distance (steps of 0.5):", (h / (4 / 3 * np.pi * np.diff(np.arange(0, 6.1, .5) ** 3))).round(1)); print("STEM disc edge over ball edge:", {k: round(float(v / np.percentile(q, 99)), 2) for k, v in RS.items()})
print("shares of the list: STEM lump part 23%, discs", round(sum(e - a for a, e in D.values()) / len(S), 3), "ball", round((49025 - 25700) / 49025, 3), "| BREADTH discs", round(float(on.mean()), 4), "within 30 of the middle", round(float((R < 30).mean()), 3))
def row(X, lo, hi):
    y = X[lo:hi]; v = np.array([np.median(L(y[s:] - y[:-s])) for s in range(1, 41)]); s = [k + 1 for k in range(5, 39) if v[k] < v[k - 1] and v[k] <= v[k + 1]]; return [(k, round(float(v[k - 1] / v.max()), 2)) for k in s]
print("rows: points come close again after ... groups (distance as a share of the farthest)"); [print("  STEM", a, row(S, a, a + 2000)) for a in range(0, 48000, 4000)]; [print("  BREADTH", a, row(b, a, a + 2000)) for a in range(1000, 297000, 24000)]
