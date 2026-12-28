"""LANYARD: the five-beat period of the sound. Test 17 of CHECKS.txt. From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/lanyard-page/fives.py > analysis/lanyard-page/fives.txt"""
import sys; sys.path.insert(0, "analysis/lanyard-page")
from measure import *
def full(x, ph=.141, T=.6666):
    """number of samples per beat at which the wave rests within 0.03 of +0.95 or -0.95"""
    y = x[1:-1]; q = (np.abs(y - x[:-2]) < .01) & (np.abs(y - x[2:]) < .01) & (np.abs(np.abs(y) - .95) < .03); k = np.floor((np.arange(1, len(x) - 1) / R - ph) / T + .5).astype(int); return np.bincount(k[q], minlength=134)[:134]
def groups(v):
    def top(u): return np.array([np.sort([u[r::n].sum() for r in range(n)])[-2:].sum() / u.sum() / min(1, 2 / n) for n in range(2, 13)])
    s = top(v); c = np.array([top(rng.permutation(v)) for _ in range(10000)]); return {n + 2: (round(float(s[n] * min(1, 2 / (n + 2))), 3), round(float((c[:, n] >= s[n]).mean()), 4)) for n in range(11)}
def alike(b, a, e, T=.6666, R=1470, K=range(1, 13)):   # b has 1,470 values a second
    w = b[int(a * R):int(e * R)]; o = []
    for k in K: o.append(round(max(like(w[:-d], w[d:]) for d in range(int((k * T - .01) * R), int((k * T + .01) * R) + 1)), 3))
    return o
if __name__ == "__main__":
    x = sound(FILE); b = band(x, 0, 150); v = full(x)
    print("a) beats with at least 50 samples of rest at the full height, beat number (remainder of 5):", [(int(i), int(i) % 5) for i in np.flatnonzero(v >= 50)]); print("   samples per beat 1 to 49, five to a line:"); [print("    ", v[i:i + 5]) for i in range(1, 50, 5)]
    print("   share at the best two places of a group of N, and share of random orders as high:", groups(v[1:50]))
    l = np.array([np.sqrt((b[int((.141 + (k - .4) * .6666) * R):int((.141 + (k + .4) * .6666) * R)] ** 2).mean()) for k in range(1, 132)]); print("   bass per beat, beats 1 to 49:", groups(l[:49] ** 2), "\n   beats 60 to 131:", groups(l[59:] ** 2))
    b = b[::30]
    for a, e in ((.5, 32), (45, 88), (0, 88)): print(f"b) wave under 150 Hz, {a} to {e} s: likeness 1 to 12 beats later {alike(b, a, e)}")
    n = 980; w = b[735:735 + 47 * n].reshape(47, n); m = [alike(np.concatenate(w[rng.permutation(47)]), 0, 47 * .6666, K=[5])[0] for _ in range(200)]; print(f"c) random orders of the beats: likeness after five 99% under {np.quantile(m, .99):.3f}, most {max(m):.3f}")
