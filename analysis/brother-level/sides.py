"""Step 2a: the exact line of each side of the square that stands twice.   -> sides.txt"""
from common import *
log = open(OUT + "sides.txt", "w")
def say(*a): print(*a); print(*a, file=log, flush=True)
B = np.roll(A, (-256, -256), (0, 1)); lit = (g > 30) | (B.max(2) > 30); eq = (abs(A - B).max(2) <= 8) & lit   # the picture and itself moved: near the middle both show the square
sd = {"left (column - row low)": lambda: -(C - R), "right (column - row high)": lambda: C - R, "upper (column + row low)": lambda: 511 - (C + R), "lower (column + row high)": lambda: C + R - 511}
other = {0: C + R - 511, 1: C + R - 511, 2: C - R, 3: C - R}
for i, (n, f) in enumerate(sd.items()):
    x = f(); ok = abs(other[i]) <= 140; ds = np.arange(120, 181)
    k = np.array([(eq & ok & (x == d)).sum() for d in ds]); m = np.array([(lit & ok & (x == d)).sum() for d in ds])
    def ll(a, b): p = np.clip(a.sum() / max(b.sum(), 1), 1e-6, 1 - 1e-6); return a.sum() * np.log(p) + (b - a).sum() * np.log(1 - p)
    L = np.array([ll(k[:j], m[:j]) + ll(k[j:], m[j:]) for j in range(5, 56)]); j = 5 + L.argmax(); near = ds[np.arange(5, 56)[L > L.max() - 2] - 1]
    say(f"{n}: last equal line at {ds[j - 1]} steps from the line through (255.5, 255.5) [possible {near.min()} to {near.max()}]; share equal inside {k[:j].sum() / m[:j].sum():.3f}, outside {k[j:].sum() / m[j:].sum():.3f}")
    say("   line by line 140 to 160, equal/lit:", " ".join(f"{d}:{a}/{b}" for d, a, b in zip(ds, k, m) if 140 <= d <= 160))
