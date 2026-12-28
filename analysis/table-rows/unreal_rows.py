"""unreal_rows.py FILE_PART L|R|D FROM TO ROW_MS [VALUES 34]: is one place of the row an offset that grows by the size two places before it? See CHECKS.txt."""
import sys, numpy as np
from confirm import load, level, rows, limits, SR
nm, ch, a, b, T = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:6]); n = int(sys.argv[6]) if len(sys.argv) > 6 else 34; T /= 1000
f = [l.rstrip("\n").split("\t")[4] for l in open("analysis/side-difference/list.tsv") if nm in l][0]; x = load(f, ch, a-.1, b+.1); y = level(x, 20, 20000); i, q = limits(y, T, 200, a+.03, b-.03, a-.1); g = np.flatnonzero(q > .3); z = y[int((i[g[0]]-a+.1)*SR):int((i[g[-1]]+T-a+.1)*SR)+20]
P = np.arange(40)/40*T/n; ph = max(P, key=lambda p: (rows(z, T, n, p)**2).mean()); M = rows(z, T, n, ph); M = M-np.median(M); s = M.std(0); print(nm, ch, f"{i[g[0]]:.4f} to {i[g[-1]]+T:.4f} s, {len(M)} rows of {n}")
print("place: mean/spread in hundredths of the highest:", " ".join(f"{k}:{100*u/abs(M).max():.0f}/{100*v/abs(M).max():.0f}" for k, (u, v) in enumerate(zip(M.mean(0), s))))
W = np.linspace(.5, 3, 60)*(np.percentile(M, 99.9)-np.percentile(M, .1)); w = [k for k in range(n) if s[k] > .12*s.max()]; print("places that move:", w); rng = np.random.default_rng(3)
def E(M, a, b, perm=None):
    A = M[:-1, a] if perm is None else M[perm, a]; return np.abs(np.exp(2j*np.pi*(M[1:, b]-M[:-1, b]-A)[:, None]/W).mean(0)), W
for name, C in (("downwards", M), ("upwards", M[::-1])):
    O = []
    for p in w:
        for r in w:
            if p == r: continue
            # b must really turn round the circle: its own steps, without a, must not be even at that width
            e = E(C, p, r)[0]; e0 = np.abs(np.exp(2j*np.pi*(C[1:, r]-C[:-1, r])[:, None]/W).mean(0)); k = (e-e0).argmax(); sh = max((E(C, p, r, rng.permutation(len(C)-1))[0]-e0).max() for _ in range(500)); O.append((e[k]-e0[k], e[k], e0[k], sh, W[k], p, r))
    O.sort(reverse=True); print(name); [print(f"   place {p} is the size of place {r}: gain {d:.2f} (evenness {e:.2f}, without the size {e0:.2f}); best of 500 shuffles {sh:.2f}; width {v:.3f}") for d, e, e0, sh, v, p, r in O[:5]]
