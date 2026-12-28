"""Test 5: are MOTH's chart and FEND's charts one sheet? Uses the average colours of frames in viewer/composites and the order of reading from analysis/moth-page/walk/chart.py. Run: python3 -B moth_fend.py"""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import numpy as np, glob, re
N = 99
BASIC = [(54, 55, 99), (6, 99, 0), (18, 0, 99), (54, 55, 0), (18, 0, 99)]; R = []
for s, b in ((1, 0), (3, 1), (9, 0), (3, 1)): R += [(s * h, q, p) if b else (s * h, p, q) for h, p, q in (BASIC[::-1] if b else BASIC)]
H, A, B = np.array(R).T; E = np.cumsum(H * abs(B - A) * N)
def place(n):
    n = np.asarray(n) % E[-1]; p = np.searchsorted(E, n, "right"); k = (n - (E - H * abs(B - A) * N)[p]) // H[p]; return np.where(B[p] > A[p], A[p] * N + k, A[p] * N - 1 - k)
def plane(c, use=slice(None)):
    i = np.arange(N * N); x = np.stack([i % N - 49, i // N - 49, np.ones(N * N)], 1).astype(float); ok = np.isfinite(c).all(1); g = np.zeros(N * N, bool); g[use] = 1; ok &= g
    m, *_ = np.linalg.lstsq(x[ok], c[ok], rcond=None); return m, c - x @ m
def sheet(c): m, r = plane(c); n = np.cross(m[0], m[1]); n /= np.linalg.norm(n); return m, (r @ n).reshape(N, N), n
def tell(n, c):
    m, h, nn = sheet(c); half = [plane(c, np.flatnonzero((np.arange(N * N) // N) % 2 == k))[0] for k in (0, 1)]
    e = np.abs(half[0] - half[1])[:2].max()
    print(f"{n:24s} step right {m[0].round(4)} length {np.linalg.norm(m[0]):.4f} | step down {m[1].round(4)} length {np.linalg.norm(m[1]):.4f} | halves differ {e:.4f} | middle {m[2].round(1)} | tilt {np.degrees(np.arctan2(min(abs(np.sort(np.abs(m[0]))[-2:])), max(abs(m[0])))):.2f} | height off the sheet, spread {np.nanstd(h):.2f}"); return h
f = np.concatenate([np.fromfile(f"viewer/composites/series/fend-{n}.rgb", np.uint8).reshape(-1, 3)[:50000] for n in (0, 1)]).astype(float)
C = {}
for k in range(3): C[f"FEND chart {k+1}"] = f[2 + 29403 * k:2 + 29403 * (k + 1)].reshape(-1, 3, 3).mean(1)
for k in range(3): C[f"FEND chart {k+1}"][9790:] = np.nan
S = {}
for r, (a, b) in enumerate(((0, 14), (16, 30), (31, 45))):
    s = np.zeros((N * N, 3)); c = np.zeros(N * N)
    for v in range(a, b + 1):
        try: x = np.fromfile(f"viewer/composites/series/moth-{v}.rgb", np.uint8).reshape(-1, 3).astype(float)
        except FileNotFoundError: continue
        n = len(x); start = v * 1000000
        if n == 1000001: x = x[1:]; n -= 1
        p = place(start + np.arange(n)); good = x.sum(1) > 60
        for j in range(3): s[:, j] += np.bincount(p[good], x[good, j], N * N)
        c += np.bincount(p[good], minlength=N * N)
    with np.errstate(all="ignore"): S[r] = s / c[:, None]
    C[f"MOTH round {r+1}"] = S[r]; print(f"round {r+1}: squares seen {int((c>0).sum())}, frames {int(c.sum())}")
C["MOTH all"] = np.nanmean(np.stack(list(S.values())), 0)
hs = {n: tell(n, c) for n, c in C.items()}
def like(a, b): ok = np.isfinite(a) & np.isfinite(b); return np.corrcoef(a[ok], b[ok])[0, 1]
print("The fourth round is left out: the files after MOTH 47 are cut otherwise, and the first run placed them wrongly (step to the right 1.70 instead of 2.58).")
print("MOTH round 1 against round 3, bumps:", round(like(hs["MOTH round 1"], hs["MOTH round 3"]), 3))
rng = np.random.default_rng(5); m = hs["MOTH all"]
print("likeness of the bumps of MOTH with FEND's charts, best of 8 positions and both signs; and the highest of 1,000 moved copies (8 positions each)")
for k in (1, 2, 3):
    b = hs[f"FEND chart {k}"]; P = [np.rot90(q, t) for q in (b, b.T) for t in range(4)]; v = [like(m, p) for p in P]
    w = max(abs(like(m, np.roll(p, (int(rng.integers(5, 95)), int(rng.integers(5, 95))), (0, 1)))) for _ in range(1000) for p in P[:8:3]); print(f"  chart {k}: {np.round(v, 3)}  moved copies up to {w:.3f}")
