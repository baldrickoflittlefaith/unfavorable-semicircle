"""Is DELOCK in UPRIGHT? See CHECKS.txt. Run: python3 -I analysis/families/lock-links/upright.py"""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
D = frames(find("*DELOCK*")); peak = D.max(0); D = D.mean(0); U = frames(find("*UPRIGHT*")).astype(float); H = D.reshape(50, 2, 50, 2).mean((1, 3))
F = np.fft.fft2; I = lambda a: np.fft.ifft2(a).real


def slides(a, b):
    """Likeness of a, slid by (r, c) and wrapped, to b."""
    a, b = a - a.mean(), b - b.mean(); return I(F(b) * np.conj(F(a))) / np.sqrt((a ** 2).sum() * (b ** 2).sum())


def top(m): i = np.unravel_index(m.argmax(), m.shape); return float(m[i]), int(i[0]), int(i[1])
con = U.std((1, 2)); keep = con > np.median(con) / 2; run = U[0].copy(); cnt = 1; path = [(0, 0)]; idx = np.where(keep)[0]
al = [U[idx[0]]]
for t in idx[1:]:
    v, r, c = top(slides(U[t], run)); path.append((r, c)); g = np.roll(U[t], (r, c), (0, 1)); al.append(g); run = (run * cnt + g) / (cnt + 1); cnt += 1
A = np.mean(al, 0); wrap = lambda v: (v + 25) % 50 - 25
print(f"{len(U)} frames, {keep.sum()} used; blank ones {np.where(~keep)[0].min() if (~keep).any() else '-'} to {np.where(~keep)[0].max() if (~keep).any() else '-'}")
print("drift from the first frame (rows, columns) at frames:", "; ".join(f"{idx[i]}: {wrap(-path[i][0])},{wrap(-path[i][1])}" for i in range(0, len(idx), 24)))
print("\nA. best slide of half-size DELOCK onto UPRIGHT")
R = {q: top(slides(f(H), A)) for q, f in ways.items()}
for q, v in R.items(): print(f"   {q}: {v[0]:.3f} at {v[1]} down, {v[2]} across")
v, r, c = R["turned 0"]; m = slides(H, A); yy, xx = np.mgrid[:50, :50]; far = np.maximum(abs(wrap(yy - r)), abs(wrap(xx - c))) > 2; print(f"   highest slide over 2 pixels away: {m[far].max():.3f}; spread of all slides {m.std():.3f}")
o = sorted(((max(top(slides(f(p), A)) for f in ways.values())[0], n) for n, p in other_pictures().items()), reverse=True)
print(f"B. {len(o)} other pictures, 8 ways each; top ones:", "; ".join(f"{n} {s:.3f}" for s, n in o[:8]))
oD = sorted(((max(top(slides(f(p), H)) for f in ways.values())[0], n) for n, p in other_pictures().items()), reverse=True); print("   the same pictures against DELOCK:", "; ".join(f"{n} {s:.3f}" for s, n in oD[:4]))
# C. loose ends: (row, column) of the last lit pixel, and the direction out of the line
E = [(0, 37, 0, 1), (5, 43, 0, 1), (11, 57, 0, 1), (17, 40, 0, 1), (66, 78, 0, -1), (75, 61, 0, -1), (86, 81, 0, -1), (92, 78, 0, -1), (56, 1, -1, 0), (79, 16, -1, 0), (42, 24, -1, 0), (50, 82, 1, 0), (7, 97, -1, 0), (15, 97, 1, 0)]


def ends(a):
    n = []
    for y, x, dy, dx in E: n.append(a[int(y / 2 - 1.5 * dy) % 50, int(x / 2 - 1.5 * dx) % 50] - a[int(y / 2 + 2 * dy) % 50, int(x / 2 + 2 * dx) % 50])
    return np.array(n)
back = np.roll(A, (-r, -c), (0, 1)); e = ends(back); allc = np.array([[(ends(np.roll(A, (-i, -j), (0, 1))) > 0).sum() for j in range(50)] for i in range(50)])
print(f"C. loose ends right in place: {(e > 0).sum()} of 14 ({np.round(e).astype(int).tolist()}); in DELOCK itself {(ends(H) > 0).sum()}; best slide over 2 pixels away {allc[far].max()}, usual {np.median(allc):.0f}")
# D. the still picture
bright = peak > 100; by, bx = np.where(bright); Y, X = np.mgrid[:100, :100]; dist = np.sqrt(np.stack([(Y - q) ** 2 + (X - w) ** 2 for q, w in zip(by, bx)]).min(0)); dh = dist.reshape(50, 2, 50, 2).min((1, 3)); safe = dh >= 4


def level(a): a = a.copy(); k = dh.round(); [a.__setitem__(safe & (k == q), a[safe & (k == q)] - a[safe & (k == q)].mean()) for q in np.unique(k[safe])]; return a
p, q = level(H), level(back); res = np.full((50, 50), np.nan)
for i in range(50):
    for j in range(50):
        k = safe & np.roll(safe, (i, j), (0, 1))
        if k.sum() >= 60: res[i, j] = np.corrcoef(np.roll(p, (i, j), (0, 1))[k], q[k])[0, 1]
f2 = np.maximum(abs(wrap(yy)), abs(wrap(xx))) > 2; print(f"D. still picture, {safe.sum()} half-size pixels: in place {res[0, 0]:.3f}; {np.isfinite(res[f2]).sum()} slides: spread {np.nanstd(res[f2]):.3f}, highest {np.nanmax(res[f2]):.3f}")
np.savez(HERE + "/work/upright.npz", A=A, back=back, H=H, D=D, r=r, c=c)
