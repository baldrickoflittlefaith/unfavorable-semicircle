"""The added step test of CHECKS.txt, change 6."""
from knocks import *
def step(x): f, p = welch(x, R, nperseg=2048); b = lambda a, z: float(db(p[(f >= a) & (f <= z)].mean())); return b(4900, 5300) - b(4200, 4600), b(1450, 1650) - b(1750, 1950)
V = [f for s, v in S.items() if s != "12" for f, t in v.values() if len(t) == 1 and t in CH]
for n, F in (("season 12", [f for f, _ in K]), ("voice clips", [V[i] for i in rng.choice(len(V), 100, replace=False)]), ("season 15 noises", [f for f, _ in S["15"].values()])):
    q = np.array([step(dec(D + f)) for f in F]); print(f"{n}: {len(q)} sounds; upper edge, rise in dB: median {np.median(q[:, 0]):.1f}, from {q[:, 0].min():.1f} to {q[:, 0].max():.1f}; lower edge, fall in dB: median {np.median(q[:, 1]):.1f}, from {q[:, 1].min():.1f} to {q[:, 1].max():.1f}")
