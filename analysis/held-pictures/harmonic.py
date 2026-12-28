"""python -B harmonic.py > harmonic.txt : change 8 of CHECKS.txt."""
from lib import *
from phase import track
P = np.load(S / "phase.npz")["P"].reshape(291, -1); P = P - P.mean(0); ph = track(); cyc = np.floor(ph).astype(int); rng = np.random.default_rng(1)
def both(ph, k): F = [(P[cyc % 2 == h] * np.exp(-2j * np.pi * k * ph[cyc % 2 == h])[:, None]).mean(0) for h in (0, 1)]; return float((F[0] * F[1].conj()).real.sum())
real = [both(ph, k) for k in np.arange(1, 9.51, .25)]; print("swings a cycle: product of the two halves"); print("; ".join(f"{k:.2f}: {v:.0f}" for k, v in zip(np.arange(1, 9.51, .25), real)))
for k in range(1, 10): c = [both(ph + rng.random(cyc.max() + 1)[cyc], k) for _ in range(500)]; print(k, round(both(ph, k)), "chance 99% under", round(np.quantile(c, .99)))
