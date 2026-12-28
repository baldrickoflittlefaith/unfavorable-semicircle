"""The main figures of the page SLIM, measured again on 25 December 2026 with code that imports none of the earlier programs.
    nice PYTHON -B analysis/slim-page/v2/again.py MP4FOLDER > analysis/slim-page/v2/again.txt      (project folder; numpy, scipy, ffmpeg)
MP4FOLDER holds "♐SLIM 0.mp4" to "♐SLIM 3.mp4", unpacked from the 2023 archive: YouTube's own MP4 files, compressed separately from the WebM files. SLIM 1 there is a copy of SLIM 2.
Not blind: every figure of part 1 to 7 was known. Part 8 (the second copies) and part 9 (the last two frames of each file) are new; what each outcome means was written before the run:
 8. The tint, the error left in round 6 and the slow wave are in the uploaded video if the MP4 shows them in the same frames; they are made by YouTube's compression if the MP4 does not. Measure: correlation, over tinted frames, of (frame less the median of its corner's other frames) in the two copies: over 0.9 = in the upload, under 0.3 = compression.
 9. Each file has 21,602 frames, 2 more than twelve minutes. Either they continue the list (they then equal the corners due at those places), repeat earlier frames, or neither."""
import glob, subprocess, sys, collections, numpy as np
from scipy import ndimage
W = [glob.glob(f"archive-org/unfavorablesemicircle_201912/youtube2/*SLIM {i}-*.webm")[0] for i in range(4)]
def frames(f):
    p = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.median(np.frombuffer(p, np.uint8).reshape(-1, 50, 50, 3)[:, 8:42, 8:42].reshape(-1, 34 * 34, 3), 1).astype(float)
C = [frames(f) for f in W]; N = 21600; R = 14130; V = np.concatenate([c[:N] for c in C]); dist = lambda a, b: np.linalg.norm(a - b, axis=-1); rng = np.random.default_rng(4)
print("1. frames in each file", [len(c) for c in C], "| joined", len(V), "| rounds begin at", [(2 + k * R, f"SLIM {(2 + k * R) // N} frame {(2 + k * R) % N}") for k in range(7)], "| round 7 has", len(V) - 2 - 6 * R)
# 2 the round, from equal pairs, by one Fourier transform for each gap
n = 1 << 18; S = np.zeros(n // 2 + 1); E = np.zeros(n // 2 + 1); one = np.abs(np.fft.rfft(np.ones(len(V)), n)) ** 2
for k in range(3, 31):
    e = np.zeros(len(V)); e[:-k] = dist(V[k:], V[:-k]) < 1.5; S += np.abs(np.fft.rfft(e, n)) ** 2; E += one * e.mean() ** 2
s = np.fft.irfft(S, n)[:86000]; x = np.fft.irfft(E, n)[:86000]; d = np.arange(86000); ok = (d >= 1000) & (x > 2); z = np.where(ok, (s - x) / np.sqrt(np.maximum(x, 1e-9)), 0); o = np.argsort(-z)[:9]
print("2. pairs 3 to 30 frames apart, equal within 1.5 levels, equal again d frames later: best d", [(int(i), round(float(s[i])), round(float(x[i]), 1)) for i in o])
print("   one wave is 342.5 frames; a round is", round(R / 342.5, 3), "waves; a video", round(N / 342.5, 3))
# 3 the surface, from the two tables alone
Q = np.loadtxt("analysis/slim-mesh/squares.csv", delimiter=",", skiprows=1, dtype=int)[:, 1:]; G = np.loadtxt("analysis/slim-mesh/corners.csv", delimiter=",", skiprows=1, dtype=int)[:, 1:]; a, b, h, c = Q.T
side = collections.Counter(); 
for r in np.stack([a, b, h, c], 1):
    for i in range(4): side[(r[i], r[(i + 1) % 4])] += 1
P = np.stack([a, b, c], 1).ravel(); used = np.bincount(P, minlength=len(G)); touch = collections.Counter((np.sort(np.stack([Q.ravel(), np.repeat(np.arange(len(Q)), 4)], 1), 1)[:, 0] * 0 + Q.ravel()).tolist())
print("3.", len(Q), "squares,", len(G), "corners, all sides of length 1:", all(np.abs(G[i] - G[j]).sum() == 1 for i, j in side), "| sides with a partner the other way:", sum(side[(j, i)] == v for (i, j), v in side.items()), "of", len(side), "| boxes", np.ptp(G, axis=0) + 1)
print("   corners never sent", int((used == 0).sum()), "| sent once or twice", int(((used > 0) & (used < 3)).sum()), "| three times or more", int((used > 2).sum()), "| most", used.max(), "| corners of one place", len(set(map(tuple, G))))
I = np.loadtxt("analysis/slim-mesh/inside.csv", delimiter=",", skiprows=1, dtype=int); B = np.zeros((36,) * 3, bool); B[tuple(I.T + 1)] = True; faces = sum(int((B ^ np.roll(B, 1, k)).sum()) for k in range(3)); print("   inside points", len(I), "in", ndimage.label(B)[1], "piece; faces between inside and outside", faces)
# 4 every corner on the videos
g = collections.defaultdict(list)
for i, p in enumerate(P): g[int(p)].append(i)
def corner_med(X, off, rounds=range(6)):
    out = {}
    for k, L in g.items():
        if len(L) < 3: continue
        L = np.array(L); i, j = np.triu_indices(len(L), 1); z = []
        for r in rounds:
            q = L + off + r * R
            if q[-1] < len(X): z.append(dist(X[q[i]], X[q[j]]))
        out[k] = np.nanmedian(np.concatenate(z)) if z else np.nan
    return out
t = np.array(list(corner_med(V, 2).values())); m = np.concatenate([list(corner_med(V, 2 + s).values()) for s in (367, 1009, 2503, 4001, 7001)]); print(f"4. {len(t)} corners sent 3 times or more: distance {np.median(t):.1f}; list moved {np.median(m):.1f}, lowest 1% {np.percentile(m, 1):.1f}; corners at or over that: {int((t >= np.percentile(m, 1)).sum())}")
print("   start of the list tried at frames 0 to 5:", [round(float(np.median(list(corner_med(V, s).values()))), 1) for s in range(6)])
# 5 the tint and the wave
T = np.arange(len(V)); per = np.arange(335, 350, .05); lum = V @ [.299, .587, .114]; lum = lum - lum.mean(); A = np.array([abs((np.exp(-2j * np.pi * T / p) * lum).sum()) for p in per]) * 2 / len(V); p0 = per[A.argmax()]; ph = np.angle((np.exp(-2j * np.pi * T / p0) * lum).reshape(4, N).sum(1), deg=True); print(f"5. wave: period {p0:.2f} frames, {A.max():.2f} levels of brightness; phase in the joined time at each video {ph.round(0)} (equal = one wave)")
res = np.full(V.shape, np.nan); num = np.zeros(len(V))
for r in range(6):
    for L in g.values():
        if len(L) < 4: continue
        q = np.array(L) + 2 + r * R
        for i in range(len(q)): res[q[i]] = V[q[i]] - np.median(np.delete(V[q], i, 0), 0)
e = np.linalg.norm(res, axis=1); have = ~np.isnan(e); phase = (T / p0) % 1; bins = (phase * 40).astype(int); prof = np.array([np.median(e[have & (bins == k)]) for k in range(40)]); quiet = prof < (prof.min() + prof.max()) / 2; print(f"   distance from the corner's other frames, in 40 parts of the wave: {prof.min():.1f} to {prof.max():.1f}; high in {(~quiet).mean():.0%} of the wave"); print("   ", prof.round(1).tolist())
on = ~quiet[bins]; run = quiet[bins]
clean = np.full((6, len(G), 3), np.nan)
for r in range(6):
    for k, L in g.items():
        q = np.array(L) + 2 + r * R; q = q[run[q]]
        if len(q): clean[r, k] = np.median(V[q], 0)
sel = [(f, r, k) for r in range(6) for k, L in g.items() if not np.isnan(clean[r, k, 0]) for f in np.array(L) + 2 + r * R if on[f]]; F = np.array([x[0] for x in sel]); K = np.stack([clean[r, k] for _, r, k in sel]); ratio = V[F] / K; low = (ratio < .93) & (ratio > .82) ; big = dist(V[F], K) > 5; same = (np.abs(ratio - 1) < .05)
print(f"   {len(F)} frames of the high part whose corner has a frame in the low part: {big.mean():.0%} differ by over 5 levels; of those, one or two colours lowered by 7 to 18% and the rest within 5%: {((low.sum(1) >= 1) & (low.sum(1) <= 2) & ((low | same).all(1)))[big].mean():.0%}; all three lowered {low.all(1)[big].mean():.1%}; middle factor of a lowered colour {np.median(ratio[low]):.3f}, middle half {np.percentile(ratio[low], [25, 75]).round(3)}")
chg = [(low[i] != low[i + 1]).any() for i in range(len(F) - 1) if F[i + 1] == F[i] + 1 and big[i] and big[i + 1]] ; oF = np.argsort(F); fl = low[oF]; ff = F[oF]; bb = big[oF]; nxt = np.where((np.diff(ff) == 1) & bb[1:] & bb[:-1])[0]; print(f"   two tinted frames in a row: other colours lowered in {np.mean([(fl[i] != fl[i + 1]).any() for i in nxt]):.0%} of {len(nxt)}")
# 6 the rounds
def turn(p, q):
    u, _, vt = np.linalg.svd((q - q.mean(0)).T @ (p - p.mean(0))); D = np.diag([1, 1, np.sign(np.linalg.det(u @ vt))]); return u @ D @ vt
def agree(p, q):
    i = rng.permutation(len(p)); A, B = i[::2], i[1::2]; M = turn(p[A], q[A]); y = (q[B] - q[A].mean(0)) @ M; return np.corrcoef(y.ravel(), (p[B] - p[A].mean(0)).ravel())[0, 1], np.degrees(np.arccos((np.trace(M) - 1) / 2)), np.median(dist(y, p[B] - p[A].mean(0)))
for r in range(1, 6): k = ~np.isnan(clean[0, :, 0]) & ~np.isnan(clean[r, :, 0]); v = agree(clean[0, k], clean[r, k]); print(f"6. round {r + 1} on round 1, {k.sum()} corners without tint: agreement on the unused half {v[0]:.3f}, turn {v[1]:.1f} degrees, distance left {v[2]:.1f}")
key = ~np.isnan(clean[0, :, 0]) & ~np.isnan(clean[5, :, 0]); M = turn(clean[0, key], clean[5, key]); ax = np.array([M[1, 2] - M[2, 1], M[2, 0] - M[0, 2], M[0, 1] - M[1, 0]]); ax /= np.linalg.norm(ax); print("   axis", ax.round(2), f"{np.degrees(np.arccos(abs(ax.sum()) / 3 ** .5)):.0f} degrees from the grey line")
edge = np.array([(i, j) for i, j in side if i < j and used[i] and used[j]]); i, j = rng.integers(0, len(G), (2, 40000))
for r in range(6): print(f"   round {r + 1}: corners joined by a side {np.nanmedian(dist(clean[r, edge[:, 0]], clean[r, edge[:, 1]])):.1f} levels apart, any two corners {np.nanmedian(dist(clean[r, i], clean[r, j])):.1f}")
seven = np.arange(2 + 6 * R, len(V)); 
for r in range(5): x = V[2 + r * R:][:len(seven)]; y = (V[seven] - clean[5, key].mean(0)) @ M + clean[0, key].mean(0); print(f"   round 7 ({len(seven)} frames), turned back, on round {r + 1}: {np.corrcoef(x.ravel(), y.ravel())[0, 1]:.3f}", end="")
print()
# 7 the start: frames 0 and 1, and the change of rounds
b9, c9 = P[3 * 4709 + 1], P[3 * 4709 + 2]; print("7. last square's corners 2 and 3 (places 14,128 and 14,129), against the corner's other frames of the SAME round and of the NEXT one:")
for r in range(6):
    for w, k in ((14128, b9), (14129, c9)):
        L = np.array([q for q in g[int(k)] if q != w]); f = 2 + r * R + w; nx = L + 2 + (r + 1) * R; nx = nx[nx < len(V)]; print(f"   round {r + 1} place {w}: same {np.median(dist(V[f], V[L + 2 + r * R])):.0f} next {np.median(dist(V[f], V[nx])) if len(nx) else float('nan'):.0f}", end=" |")
print()
for w, k in ((0, b9), (1, c9)): L = np.array([q for q in g[int(k)] if q < 14128]); print(f"   SLIM 0 frame {w} {V[w]}: the corner in round 1 {np.median(V[L + 2], 0)}, round 5 {np.median(V[L + 2 + 4 * R], 0)}")
# 8 the second copies
M4 = [frames(f"{sys.argv[1]}/♐SLIM {i}.mp4") for i in range(4)]; print("8. MP4 frames", [len(x) for x in M4], "| SLIM 1 and 2 equal:", np.array_equal(M4[1], M4[2]))
X = np.full(V.shape, np.nan)
for v in (0, 2, 3):
    w, m = C[v][:N], M4[v]; off = 0; at = np.full(N, -1); o0 = min(range(-120, 121), key=lambda o: np.median(dist(w[200:500], m[200 + o:500 + o]) if 200 + o >= 0 else 999)); off = o0; steps = [o0]
    for f in range(N):
        if not 0 <= f + off < len(m): continue
        L = slice(f, min(f + 6, N)); cost = {o: np.mean(dist(w[L], m[f + o:f + o + (L.stop - f)])) for o in range(off - 4, off + 5) if 0 <= f + o and f + o + (L.stop - f) <= len(m)}
        if cost and off in cost:
            best = min(cost, key=cost.get)
            if cost[best] < .4 * cost[off]: off = best; steps.append(off)
        if dist(w[f], m[f + off]) < 14: at[f] = f + off
    ok = at >= 0; X[v * N + np.where(ok)[0]] = m[at[ok]]; dd = dist(w[ok], m[at[ok]]); print(f"   SLIM {v}: shift {steps[0]} at the start, {steps[-1]} at the end, {len(steps) - 1} changes; {ok.mean():.1%} of the frames found again, {np.median(dd):.1f} levels apart (middle), 95% under {np.percentile(dd, 95):.1f}")
have2 = ~np.isnan(X[F, 0]) & big; r1 = V[F] - K; clean2 = np.full((6, len(G), 3), np.nan)
for r in range(6):
    for k, L in g.items():
        q = np.array(L) + 2 + r * R; q = q[run[q]]; q = q[~np.isnan(X[q, 0])]
        if len(q): clean2[r, k] = np.median(X[q], 0)
K2 = np.stack([clean2[r, k] for _, r, k in sel]); use = have2 & ~np.isnan(K2[:, 0]); r2 = X[F] - K2; print(f"   tinted frames in both copies: {use.sum()}; correlation of the tint {np.corrcoef(r1[use].ravel(), r2[use].ravel())[0, 1]:.3f}; with the next frame instead {np.corrcoef(r1[use][:-1].ravel(), r2[use][1:].ravel())[0, 1]:.3f}")
k = ~np.isnan(clean2[0, :, 0]) & ~np.isnan(clean2[5, :, 0]) & key; v = agree(clean2[0, k], clean2[5, k]); left = lambda c0, c5: (c5[k] - clean[5, key].mean(0)) @ M + clean[0, key].mean(0) - c0[k]; u, w = left(clean[0], clean[5]), left(clean2[0], clean2[5]); print(f"   round 6 on round 1 in the MP4 alone, {k.sum()} corners: agreement {v[0]:.3f}, turn {v[1]:.1f}, left {v[2]:.1f}; what is left, WebM against MP4: correlation {np.corrcoef(u.ravel(), w.ravel())[0, 1]:.3f}")
# 9 the two extra frames
print("9. the last two frames of each file (21,600 and 21,601):")
for v in range(4):
    for f in (21600, 21601):
        J = v * N + f; r, p = divmod(J - 2, R); k = P[p]; L = np.array(g[int(k)]) + 2 + r * R; L = L[(L < len(V))]; back = dist(C[v][:f], C[v][f]); print(f"   SLIM {v} frame {f} {C[v][f]}: due corner's colour {np.median(V[L], 0) if len(L) else None}, distance {np.median(dist(V[L], C[v][f])) if len(L) else float('nan'):.0f}; nearest earlier frames {[(int(q), round(float(back[q]), 1)) for q in np.argsort(back)[:2]]}; frame before {dist(C[v][f - 1], C[v][f]):.0f}")
