"""What would have been seen: pieces of CULLET's list put into BROAD and GOLDEN. Marks in CHECKS.txt, 5. Only the steps in red-green-blue and in direction are used here, so the figures are a lower limit."""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import numpy as np
from lists import raw, C
import scan
rng = np.random.default_rng(5)
L0 = raw(C + "one-offs/cullet.rgb").astype(float); G = L0[:len(L0) // 6 * 6].reshape(-1, 6, 3); side = np.linalg.norm(G[:, 0] - G[:, 1], axis=1); print("side of CULLET's squares, middle:", np.median(side).round(2))
pics = {"BROAD": raw(C + "series/broad-3.rgb")[:300000 // 1000 * 1000].reshape(-1, 1000, 3)[:100], "GOLDEN": raw(C + "one-offs/golden.rgb")[:769 * 769].reshape(769, 769, 3)[:300]}
def scores(p):
    out = {}; h, W = p.shape[:2]; x = p.reshape(-1, 3); sig = None
    for rd, y, L, start, cols in scan.readings(x, W, 1.):
        if rd not in ("whole", "pixels 0::2", "pixels 1::2", "rows", "rows, columns 0::2", "rows, columns 1::2") or len(start) < 2: continue
        grid = np.arange(1, L // 2) / L; F = np.r_[1 / 6, 1 / 4, 1 / 3, grid]; far = np.array([min(abs(f - k) for k in (1/6, 1/4, 1/3)) * L > 2.4 and 6 / L < f < .5 - 3 / L for f in grid]); S = scan.signals(y)
        for s in ("steps rgb", "steps direction"):
            P, good = scan.spectrum(S[s], L, start, F); R = np.ones_like(P)
            for j, f in enumerate(F):
                d = np.abs(grid - f) * L; m = P[:, 3:][:, (d > 2.4) & (d < 9.6)].mean(1); R[:, j] = np.where(m > 0, P[:, j] / np.maximum(m, 1e-12), 1)
            n = len(start) // cols; b = np.full(len(F), -9.); w = np.zeros(len(F))
            for c in range(cols):
                v, a = scan.windows(R[c * n:(c + 1) * n], good[c * n:(c + 1) * n]); q = v > b; b[q] = v[q]; w[q] = np.array([t[1] if t else 0 for t in a])[q]
            top = b[3:][far].max(); j = 2 if "::2" in rd else 0
            if b[j] >= 8 and b[j] >= 1.5 * top and w[j] >= 4: out[(rd, s)] = round(float(b[j] / top), 1)
    return out
for nm, P in pics.items():
    P = P if nm == "GOLDEN" else P; h, W = P.shape[:2]
    print(nm, "without a planted list:", scores(P) or "nothing")
    for sd in (1., 2., 4.):
        for kind in ("as it is", "brightness changed", "brightness changed, every second pixel"):
            row = []
            for n in (240, 960, 3840, 15360, 30720):
                hits = 0
                for trial in range(3):
                    p = P.copy(); k = n // 240
                    if k > h: hits = -1; break
                    a = rng.integers(0, len(G) - n) * 6; q = L0[a:a + n]; q = (q - q.mean(0)) * sd / np.median(side); q = np.clip(q, -80, 80) + 120
                    if kind != "as it is": q = q * rng.uniform(.4, 1, (n, 1))
                    q = np.clip(np.round(q + rng.normal(0, 1, q.shape)), 0, 255).astype(np.uint8).reshape(k, 240, 3); r0 = rng.integers(0, h - k + 1); c0 = rng.integers(0, W - 240 + 1)
                    if "second" in kind: p[r0:r0 + k, c0:c0 + 240:2] = q[:, ::2]
                    else: p[r0:r0 + k, c0:c0 + 240] = q
                    hits += bool(scores(p))
                row.append(f"{n}: {hits}/3" if hits >= 0 else f"{n}: -")
            print(f"{nm}, side {sd:.0f}, {kind}: " + ", ".join(row), flush=True)
