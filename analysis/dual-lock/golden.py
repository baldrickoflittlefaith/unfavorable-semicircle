"""Are parts of DUAL speckled across GOLDEN?  python3 analysis/dual-lock/golden.py
1. Same place: does pixel k of GOLDEN hold DUAL's point k, more often than DUAL's point k + shift?
2. In space: do GOLDEN's colours lie on DUAL's surface more than on DUAL turned or mirrored (the other 47 ways to swap and flip axes)?"""
import itertools, numpy as np
from pics import *
G = img(DOC + "june_22_GOLDEN_version.png").reshape(-1, 3); D = rgb(*[f"{SER}dual-{i}.rgb" for i in range(10)]); D = D[:len(D) // 2 * 2].reshape(-1, 2, 3).mean(1); n = len(G)
D = D[:n] if len(D) >= n else np.concatenate([D, np.zeros((n - len(D), 3), np.float32)]); lit = G.max(1) > 40; print("pixels", n, "GOLDEN lit", lit.sum(), "DUAL points", (D.max(1) > 0).sum())
r = np.random.default_rng(0); sh = [0, 1, -1, 2, -2, 769, -769] + list(r.integers(2000, n - 2000, 200)); 
for tol in (3, 6, 12):
    f = np.array([(np.abs(G - np.roll(D, -s, 0)).max(1) <= tol)[lit].mean() for s in sh]); print(f"1. within {tol}: same place {f[0]:.5f}; nearby {f[1:7].round(5)}; 200 random shifts mean {f[7:].mean():.5f} sd {f[7:].std():.5f} highest {f[7:].max():.5f}")
P = np.unique(D[D.max(1) > 0].round().astype(int), axis=0); q = 4; O = np.zeros((64, 64, 64), bool); O[tuple((P // q).T)] = 1; S = O.copy()
im = G.reshape(769, 769, 3); h = 384; parts = {"whole": im, "top left": im[:h, :h], "top right": im[:h, h:], "bottom left": im[h:, :h], "bottom right": im[h:, h:]}
for name, a in parts.items():
    a = a.reshape(-1, 3); a = a[a.max(1) > 40]; c, w = np.unique((a // q).astype(int), axis=0, return_counts=True); res = {}
    for o in itertools.permutations(range(3)):
        for fl in itertools.product((0, 1), repeat=3):
            T = np.transpose(O, o)
            for ax in range(3):
                if fl[ax]: T = np.flip(T, ax)
            res["".join("RGB"[k] for k in o) + "".join("+-"[k] for k in fl)] = (w[T[c[:, 0], c[:, 1], c[:, 2]]].sum() / w.sum(), T[c[:, 0], c[:, 1], c[:, 2]].mean())
    for i, k in ((0, "pixels"), (1, "different colours")):
        v = np.array([x[i] for x in res.values()]); t = res["RGB+++"][i]; print(f"2. {name}: share of {k} on DUAL as it is {t:.4f}; rank {1 + (v > t).sum()} of 48; mean {v.mean():.4f} sd {v.std():.4f} highest {v.max():.4f} ({max(res, key=lambda z: res[z][i])})")
