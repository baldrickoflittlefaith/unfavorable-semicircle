"""gate.py : change 13 of CHECKS.txt. Is the pulse cut out of a running row of waves by a gate with an even clock?"""
from common import *
X = dec(LOCK, 2, 0, 62); y = bp(X[:, 1], 15, 330); T = np.load(W+"pulsetimes.npy"); N = np.array([0, 1, 2, 8, 9, 10, 11, 16, 17, 18, 24, 25, 26]); ms = SR//1000
rank = lambda v: np.argsort(np.argsort(v)).astype(float); sp = lambda a, b: np.corrcoef(rank(a), rank(b))[0, 1]
def size(t, c, h=6): i = int(round(t))+int(c*ms); v = y[i-h*ms:i+h*ms]; return v.max()-v.min()
early = np.array([size(t, -78) for t in T]); late = np.array([size(t, 61) for t in T]); d = lambda c: (lambda z: z-z.mean())(T-N*c); rng = np.random.default_rng(1)
print("pulse, d in samples, early wave, late wave:"); [print("  ", n, round(float(a)), round(float(b), 3), round(float(c), 3)) for n, a, b, c in sorted(zip(N, d(OWN), early, late), key=lambda z: z[1])]
z = np.array([(lambda q: (sp(q, early), sp(q, late)))(rng.permutation(13)) for _ in range(20000)])
for nm, c in (("LOCK's clock 11,815.4", OWN), ("the loop's third 11,838.1", 11838.1), ("12,000", 12000.)): a, b = sp(d(c), early), sp(d(c), late); print(f"{nm}: early {a:+.2f} (chance {np.mean(z[:, 0] >= a):.5f}), late {b:+.2f} (chance {np.mean(z[:, 1] <= b):.5f})")
C = np.arange(11562, 12390, .5); s = np.array([sp(d(c), early)-sp(d(c), late) for c in C]); m = s.max(); print(f"clock with the best order: {C[s >= m-1e-9].min()} to {C[s >= m-1e-9].max()} ({m:.2f} of 2); within 0.1 of it: {C[s >= m-.1].min()} to {C[s >= m-.1].max()}; at 11,815.4: {sp(d(OWN), early)-sp(d(OWN), late):.2f}")
