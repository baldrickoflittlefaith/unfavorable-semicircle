"""The tests of CHECKS.txt.   nice PYTHON -B analysis/slim-page/rounds.py > analysis/slim-page/rounds.txt    (from the project folder; also saves scan.npy, for figures.py)"""
import itertools, sys, numpy as np
raw = lambda k: np.fromfile(f"viewer/composites/{k}.rgb", np.uint8).reshape(-1, 3).astype(float)
V = [raw(f"series/slim-{i}")[:21600] for i in range(4)]; P = 14130; rng = np.random.default_rng(7)
def eq(x, gaps): return np.stack([np.r_[np.linalg.norm(x[g:] - x[:-g], axis=1) < 2, np.zeros(g, bool)] for g in gaps])
def both(E, d): a, b = E[:, :-d], E[:, d:]; return int((a & b).sum()), float((a.sum(1) * b.mean(1)).sum())
def scan(E, lo, hi):
    n = E.shape[1]; Z = E - E.mean(1, keepdims=True); f = np.fft.rfft(Z, 2 * n); s = np.fft.irfft((np.abs(f) ** 2).sum(0), 2 * n)[:n] / np.sqrt(np.maximum(n - np.arange(n), 1)); s = s[lo:hi]; return s / (1.4826 * np.median(np.abs(s - np.median(s))))
S = np.concatenate(V); n = len(S); print("joined", n, "frames =", round(n / P, 3), "rounds of", P, "frames,", P // 3, "threes,", P / 30, "s")
print("A. pairs 7 to 40 frames apart, equal within 2 levels at both places"); E = eq(S, range(7, 41)); other = [d for d in rng.integers(1000, 84000, 400) if min(d % P, P - d % P) > 60][:300]; O = [(a, b) for a, b in (both(E, int(d)) for d in other)]
print(f"   {len(O)} other distances: seen/chance median {np.median([a / b for a, b in O]):.2f}, highest {max(a / b for a, b in O if b > 5):.2f} (with over 5 expected)")
for k in range(1, 7): a, b = both(E, k * P); print(f"   {k} rounds, {k * P} frames, shared {n - k * P}: seen {a}, chance {b:.1f}, ratio {a / b:.1f}")
print("B. scan of all distances, pairs 1 to 6 apart"); E = eq(S, range(1, 7)); s = scan(E, 1000, 85000); np.save("analysis/slim-page/scan.npy", s.astype("f4"))
q = s.copy(); 
for _ in range(9): k = int(q.argmax()); print(f"   distance {k + 1000}  = {(k + 1000) / P:.4f} rounds, score {q[k]:.1f}"); q[max(0, k - 40):k + 41] = -99
print("C. other orders of the four videos: sum of the scores at 1 to 5 rounds"); r = []
for o in itertools.permutations(range(4)): z = scan(eq(np.concatenate([V[i] for i in o]), range(1, 7)), 1000, 85000); r.append((round(float(sum(z[k * P - 1000] for k in range(1, 6))), 1), "".join(map(str, o))))
print("  ", sorted(r)[::-1][:6], "... lowest", sorted(r)[0])
print("D. controls, highest score at any distance"); D = raw("one-offs/diagonal"); z = scan(eq(D, range(1, 7)), 1000, len(D) - 1400); print("   DIAGONAL", len(D), "frames:", round(float(z.max()), 1), "at", int(z.argmax()) + 1000)
W = np.concatenate([v[2:21599].reshape(-1, 3, 3)[rng.permutation(7199)].reshape(-1, 3) for v in V]); z = scan(eq(W, range(1, 7)), 1000, 85000); print("   SLIM, threes shuffled:", round(float(z.max()), 1), "at", int(z.argmax()) + 1000)
W = np.concatenate([V[0], V[1][::-1], V[2], V[3][::-1]]); z = scan(eq(W, range(1, 7)), 1000, 85000); print("   SLIM 1 and 3 run backwards:", round(float(z.max()), 1), "at", int(z.argmax()) + 1000)
print("E. the slow wave, all four videos as one"); t = np.arange(21600); G = [v.mean(1) - v.mean() for v in V]; per = np.arange(341, 344, .01)
def off(ph, pr): c = ph - 2 * np.pi * 21600 * np.arange(4)[None] / pr[:, None]; m = np.angle(np.exp(1j * c).mean(1)); return np.abs(np.angle(np.exp(1j * (c - m[:, None])))).max(1)
ph = np.array([np.angle((g * np.exp(-2j * np.pi * t / 342.45)).sum()) for g in G]); ph0 = ph[None] + 0; 
# phase of a video at its own frame 0, seen at period p, moves a little with p; it is measured again for each p
a = np.array([[np.angle((g * np.exp(-2j * np.pi * t / p)).sum()) for g in G] for p in per]); w = np.array([off(a[i][None], per[i:i + 1])[0] for i in range(len(per))]); k = int(w.argmin()); print(f"   best common period {per[k]:.2f} frames; phases at each start, degrees {np.degrees(a[k]).round(0)}; advance expected {np.degrees(2 * np.pi * 21600 / per[k]) % 360:.0f} a video; furthest from the common phase {np.degrees(w[k]):.0f} degrees")
pr = np.arange(341, 344, .05); lucky = np.array([np.degrees(off(rng.uniform(-np.pi, np.pi, 4)[None], pr).min()) for _ in range(20000)]); print(f"   random phases, same free period: as close in {(lucky <= np.degrees(w[k])).mean():.2%}, within 45 degrees in {(lucky <= 45).mean():.0%}")
print("F. last two frames of each video, and the first two of the next"); R = [raw(f"series/slim-{i}") for i in range(4)]
for i in range(4): print(f"   SLIM {i}: 21598 to 21601", R[i][-4:].astype(int).tolist(), "| next starts", R[i + 1][:2].astype(int).tolist() if i < 3 else "-")
print("G. each round on its own: spread in three directions, and the best turn onto round 1 (correlation of positions, fitted on half and tested on the other)")
Q = [S[k * P:(k + 1) * P] for k in range(7)]
for k, x in enumerate(Q):
    m = len(x) // 2; A, B = Q[0][:len(x)] - Q[0][:len(x)].mean(0), x - x.mean(0); u, _, vt = np.linalg.svd(B[:m].T @ A[:m]); print(f"   round {k + 1}, {len(x)} frames: spread {np.sqrt(np.linalg.eigvalsh(np.cov(x.T)))[::-1].round(1)}, onto round 1 {np.corrcoef((B[m:] @ u @ vt).ravel(), A[m:].ravel())[0, 1]:.3f}")
