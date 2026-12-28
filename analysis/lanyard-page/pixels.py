"""LANYARD: the period of each pixel by itself. Later addition 10 of CHECKS.txt. From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/lanyard-page/pixels.py MP4 > analysis/lanyard-page/pixels.txt"""
import sys; sys.path.insert(0, "analysis/lanyard-page")
from tens import *
PER = 1 / np.linspace(1 / 60, .5, 1200); h = np.hanning(97)[:, None]; W = np.exp(-2j * np.pi * np.outer(1 / PER, np.arange(97)))
def best(q): q = (q - q.mean(0)) * h; return PER[(np.abs(W @ q) ** 2).argmax(0)]
if __name__ == "__main__":
    b, K = pictures(sys.argv[1]); a = frames(FILE).astype(np.float32).mean(3)
    for n, Q in (("archive", b[K]), ("here", a[K])):
        for s, T in ((0, 17.8), (97, 19.0), (194, 19.7)):
            q = Q[s:s + 97].reshape(97, -1); q = q[:, q.std(0) > 5]; r = best(q); share = lambda r: 100 * (abs(r / T - 1) < .05).mean(); c = [share(best(q[rng.permutation(97)])) for _ in range(200)]; e = np.histogram(r, [2, 3, 3.6, 4.2, 6, 10, 15, 17, 21, 30, 61])[0]
            print(f"{n}, pictures {s} to {s + 96}: {q.shape[1]} pixels vary; within 5% of {T}: {share(r):.1f}%, random orders {np.mean(c):.1f}%, at most {max(c):.1f}% | 3.6 to 4.2: {100 * ((r > 3.6) & (r < 4.2)).mean():.1f}% | pixels by period 2, 3, 3.6, 4.2, 6, 10, 15, 17, 21, 30, 60: {e.tolist()}", flush=True)
