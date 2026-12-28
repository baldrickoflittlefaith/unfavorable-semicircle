"""Is anything left in LOCK's frames once the picture is taken away?  Dot place, presence, size, brightness.  See plan.txt.
python3 -I dots.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
tests = []
def note(name, p, text, family=True): tests.append((p, name, text)); print(f"{name}: {text}  chance {p:.3g}", flush=True)
def even(name, v, k):
    h = np.bincount(v, minlength=k); e = len(v) / k; x = ((h - e) ** 2 / e).sum(); note(name, p_chi(x, k - 1), f"n {len(v)}, unevenness {x / (k - 1):.3f} (1 is even), most in one {h.max()}")
def table(name, a, b, ka, kb):
    h = np.bincount(a * kb + b, minlength=ka * kb).reshape(ka, kb); e = h.sum(1, keepdims=True) * h.sum(0) / h.sum(); k = (ka - 1) * (kb - 1); x = ((h - e) ** 2 / e).sum(); note(name, p_chi(x, k), f"n {len(a)}, unevenness {x / k:.3f}")
def corr(name, a, b): r = np.corrcoef(a, b)[0, 1]; note(name, p_z(np.arctanh(r) * (len(a) - 3) ** .5), f"n {len(a)}, r {r:+.4f}")
L = frames("lock"); R = frames("relock"); assert len(L) == len(R) == N
def med(a): return np.median(a.reshape(N, -1), 1)
ml, mr = med(L), med(R); dl = ml[:, None] - L.reshape(N, -1); dr = mr[:, None] - R.reshape(N, -1)
new = dr.copy(); new[1:] -= dr[:-1]
il, ir = dl.argmax(1), new.argmax(1); r = np.arange(N)
okl = (ml >= 40) & (dl[r, il] >= .5 * (ml - 16)); okr = (mr >= 40) & (new[r, ir] >= .5 * (mr - 16)) & (dr[r, ir] >= .5 * (mr - 16))
print("clear dots: LOCK", okl.sum(), "of", (ml >= 40).sum(), " RELOCK", okr.sum(), "of", (mr >= 40).sum())
W = {}
for n, i, ok in (("LOCK", il, okl), ("RELOCK", ir, okr)):
    x, y = i[ok] % 50, i[ok] // 50; W[n] = (ok, i % 50, i // 50)
    even(n + " places", i[ok], 2500); even(n + " x", x, 50); even(n + " y", y, 50); corr(n + " x with y", x, y)
ok, x, y = W["LOCK"]
for gap in (1, 2):
    k = np.flatnonzero(ok[:-1] & ok[1:] & (np.diff(PIX) == gap)); a, b = k, k + 1; dx, dy = (x[b] - x[a]) % 50, (y[b] - y[a]) % 50; g = f"next frame, {gap} apart: "
    even(g + "step in x", dx, 50); even(g + "step in y", dy, 50); even(g + "both steps", dy * 50 + dx, 2500); corr(g + "x with x", x[a], x[b]); corr(g + "y with y", y[a], y[b])
    if gap == 1:
        for n1, u in (("x", x), ("y", y)):
            for n2, v in (("x", x), ("y", y)): table(g + f"table of {n1} against next {n2}", u[a], v[b], 50, 50)
def shifts(name, pa, ca, pb, cb, same):
    """how often the place agrees at every shift along the picture"""
    n = 1 << 17; t = np.zeros(n // 2 + 1, complex); m = np.zeros(n); q = np.zeros(n); m[pa] = 1; q[pb] = 1
    for c in range(2500):
        u = np.zeros(n); v = np.zeros(n); u[pa[ca == c]] = 1; v[pb[cb == c]] = 1; t += np.conj(np.fft.rfft(u)) * np.fft.rfft(v)
    hit = np.rint(np.fft.irfft(t, n)).astype(int); tot = np.rint(np.fft.irfft(np.conj(np.fft.rfft(m)) * np.fft.rfft(q), n)).astype(int)
    s = np.r_[1:62500] if same else np.r_[0:62500, n - 62499:n]; s = s[tot[s] > 0]; p = np.array([p_pois(hit[j], tot[j] / 2500) for j in s]); j = p.argmin(); d = s[j] if s[j] < n // 2 else s[j] - n
    note(name, min(1, p[j] * len(s)), f"{len(s)} shifts, best at {d}: {hit[s[j]]} agreements, {tot[s[j]] / 2500:.1f} expected (chance already times the shifts); overall {hit[s].sum()} against {tot[s].sum() / 2500:.0f}")
A = np.flatnonzero(ok); shifts("repeats at every distance", PIX[A], il[A], PIX[A], il[A], True)
where = np.full(62500 + 250, -1); where[PIX[A]] = A; k = A[where[PIX[A] + 250] >= 0]; b = where[PIX[k] + 250]
even("pixel below: step in x", (x[b] - x[k]) % 50, 50); even("pixel below: step in y", (y[b] - y[k]) % 50, 50)
c = Q[PIX].astype(int); col, row = PIX % 250, PIX // 250
for n, v in (("x", x), ("y", y)):
    for m, u in (("red", c[:, 0]), ("green", c[:, 1]), ("blue", c[:, 2]), ("luma", ml), ("column", col), ("row", row)): corr(f"{n} with {m}", v[A], u[A])
    for m, u in (("column", col), ("row", row), ("red", c[:, 0]), ("green", c[:, 1]), ("blue", c[:, 2])): even(f"{n} minus {m}, modulo 50", (v[A] - u[A]) % 50, 50)
lum = np.log(ml[A] - 15); h = np.bincount(il[A], minlength=2500); s = np.bincount(il[A], lum, minlength=2500); g = h > 0; between = (s[g] ** 2 / h[g]).sum() - lum.sum() ** 2 / len(A)
f = between / lum.var(); note("brightness by place", p_chi(f, g.sum() - 1), f"unevenness {f / (g.sum() - 1):.3f}")
okR, xr, yr = W["RELOCK"]; k = np.flatnonzero(ok & okR); e = len(k) / 2500; hit = (il[k] == ir[k]).sum()
note("RELOCK same place", p_pois(hit, e), f"{hit} of {len(k)} frames, {e:.1f} expected")
even("RELOCK minus LOCK, x", (xr[k] - x[k]) % 50, 50); even("RELOCK minus LOCK, y", (yr[k] - y[k]) % 50, 50)
B = np.flatnonzero(okR); shifts("LOCK against RELOCK, every shift", PIX[A], il[A], PIX[B], ir[B], False); shifts("LOCK against RELOCK backwards, every shift", PIX[A], il[A], 62499 - PIX[B], ir[B], False)
u, v = x[k], y[k]
for n, (a, b) in {"mirrored": (49 - u, v), "upside down": (u, 49 - v), "half turn": (49 - u, 49 - v), "x and y swapped": (v, u), "quarter turn": (49 - v, u), "other quarter turn": (v, 49 - u), "swapped and half turn": (49 - v, 49 - u)}.items():
    hit = ((a == xr[k]) & (b == yr[k])).sum(); note("RELOCK place, " + n, p_pois(hit, e), f"{hit}, {e:.1f} expected")
def darker(name, i, ok, d):
    j = np.flatnonzero(ok); val = np.clip(d[j, i[j]], -30, 30).astype(float); ctl = np.mean([np.clip(d[j, i[np.roll(j, s)]], -30, 30) for s in range(50, 250)], 0); w = val - ctl
    note(name, p_z(w.mean() / (w.std() / len(w) ** .5)), f"n {len(j)}, mean difference {w.mean():+.4f} levels, error {w.std() / len(w) ** .5:.4f}")
darker("RELOCK darker at LOCK's dot", il, ok, dr); darker("LOCK darker at RELOCK's dot", ir, okR, dl)
print("\nbrightness left after subtracting the posted picture")
want = 16 + (65.481 * c[:, 0] + 128.553 * c[:, 1] + 24.966 * c[:, 2]) / 255; el, er = ml - want, mr - want
for n, e_ in (("LOCK", el), ("RELOCK", er)): print(f" {n}: mean {e_.mean():+.3f}, spread {e_.std():.3f}, within 1 level {(abs(e_) <= 1).mean():.5f}, within 2 {(abs(e_) <= 2).mean():.5f}, largest {abs(e_).max():.1f}")
F = np.linalg.lstsq(np.c_[np.ones(N), c], np.c_[el, er], rcond=None)[0]; z = np.c_[el, er] - np.c_[np.ones(N), c] @ F; w = (ml >= 40)
rl, rr = z[:, 0], z[:, 1]; j = np.flatnonzero(w[:-1] & w[1:])
corr("left-over brightness, LOCK with RELOCK", rl[w], rr[w]); corr("left-over brightness, next frame", rl[j], rl[j + 1]); rm = np.array([rl[w & (row == q)].mean() if (w & (row == q)).any() else np.nan for q in range(250)])
hh = np.array([(w & (row == q)).sum() for q in range(250)]); g = hh > 0; f = (hh[g] * (rm[g] - rl[w].mean()) ** 2).sum() / rl[w].var(); note("left-over brightness by row", p_chi(f, g.sum() - 1), f"unevenness {f / (g.sum() - 1):.3f}")
print("\ndots present, second dots, size (LOCK)")
for lo, hi in ((16, 20), (20, 30), (30, 40), (40, 60), (60, 256)):
    q = (ml >= lo) & (ml < hi); print(f" luma {lo}-{hi - 1}: {q.sum()} frames, clear dot in {(dl[r, il] >= .5 * (ml - 16))[q & (ml > 18)].sum()}, any dark pixel in {(dl.max(1) >= 2)[q].sum()}")
q = np.flatnonzero(ml >= 60); D = dl[q].reshape(-1, 50, 50) >= (.5 * (ml[q] - 16))[:, None, None]; n = D.sum((1, 2)); print(" bright frames by number of pixels at least half black:", dict(zip(*[u.tolist() for u in np.unique(n, return_counts=True)])))
odd = q[n != 1]; print(" the odd ones (frame, luma, places):", [(int(i), int(ml[i]), [(int(v % 50), int(v // 50)) for v in np.flatnonzero(dl[i] >= .5 * (ml[i] - 16))][:6]) for i in odd[:30]])
D4 = dl[q].copy(); D4[np.arange(len(q)), il[q]] = 0; yy, xx = np.divmod(np.arange(2500), 50); far = np.maximum(abs(xx[None] - x[q][:, None]), abs(yy[None] - y[q][:, None])) > 8
D4 = np.where(far, D4, 0); print(" bright frames with a pixel 4 or more darker, over 8 pixels away from the dot:", (D4.max(1) >= 4).sum())
print("\nthe picture's own colours")
lit = Q.max(1) >= 60; I = Q.reshape(250, 250, 3); K = lit.reshape(250, 250)
for a, b in ((0, 1), (0, 2), (1, 2)): corr("colour " + "RGB"[a] + " with " + "RGB"[b], Q[lit, a], Q[lit, b])
for ch in range(3):
    m = K[:, 1:] & K[:, :-1]; corr("colour " + "RGB"[ch] + ", pixel to the right", I[:, :-1, ch][m], I[:, 1:, ch][m]); m = K[1:] & K[:-1]; corr("colour " + "RGB"[ch] + ", pixel below", I[:-1, :, ch][m], I[1:, :, ch][m])
print(f"\n{len(tests)} tests. Counted as real only under {.01 / len(tests):.2g}. Those under 0.05, smallest first:")
for p, n, t in sorted(tests): 
    if p < .05: print(f"  {p:.3g}  {n}: {t}")

