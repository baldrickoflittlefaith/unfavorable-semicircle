"""python -B phase.py > phase.txt : mark 4 of CHECKS.txt. Writes SCRATCH/phase.npz."""
from lib import *
from scipy.ndimage import uniform_filter
CO = np.polyfit([48, 145, 242], [17.82, 19.00, 19.74], 2)
def track(f=1.0): return np.r_[0, np.cumsum(1 / (np.polyval(CO, np.arange(291)[:-1] + .5) * f))]
def like(x, y): x = x - x.mean(); y = y - y.mean(); return float((x * y).sum() / np.sqrt((x * x).sum() * (y * y).sum()))
fine = lambda x: x - uniform_filter(x, (0, 3, 3))
def halves(P, bins, half, K):
    M = [np.array([P[(bins == b) & (half == h)].mean(0) if ((bins == b) & (half == h)).any() else P[half == h].mean(0) for b in range(K)]) for h in (0, 1)]
    c = like(M[0] - P[half == 0].mean(0), M[1] - P[half == 1].mean(0)); return c, float((fine(M[0]) * fine(M[1])).mean())
def main(P, K, name, rng, n=1000):
    ph = track(); bins = np.floor((ph % 1) * K).astype(int); half = np.floor(ph).astype(int) % 2; s = halves(P, bins, half, K); r = np.empty((n, 2))
    for i in range(n):
        q = bins.copy()
        for h in (0, 1): j = np.flatnonzero(half == h); q[j] = bins[rng.permutation(j)]
        r[i] = halves(P, q, half, K)
    w = []
    for f in np.arange(.70, 1.401, .01):
        if .945 < f < 1.055: continue
        p = track(f); w.append((halves(P, np.floor((p % 1) * K).astype(int), np.floor(p).astype(int) % 2, K)[0], round(float(f), 2)))
    print(f"{name}, {K} pieces: halves alike {s[0]:.3f} (random groups: 99% under {np.quantile(r[:, 0], .99):.3f}, most {r[:, 0].max():.3f}; wrong rhythms: most {max(w)[0]:.3f} at {max(w)[1]} times); half and double: {[round(halves(P, np.floor((track(f) % 1) * K).astype(int), np.floor(track(f)).astype(int) % 2, K)[0], 3) for f in (.5, 2)]}")
    print(f"   shared fine detail {s[1]:.1f} (random groups: middle {np.median(r[:, 1]):.1f}, 99% under {np.quantile(r[:, 1], .99):.1f}); of single pictures, all their detail, shared or not {(fine(P) ** 2).mean():.1f}")
    cyc = np.floor(ph).astype(int); T = [[], [], [], []]; D = [[], [], [], []]
    for i in range(len(P)):
        o = np.flatnonzero((bins == bins[i]) & (cyc != cyc[i])); far = np.flatnonzero(cyc != cyc[i]); t = ph - ph[i]; a, b = np.abs(t - 1).argmin(), np.abs(t + 1).argmin(); one = P[a] if t[a] > .9 else P[b]
        for k, q in enumerate((P[far].mean(0), one, P[o].mean(0), P[rng.choice(far, len(o), replace=False)].mean(0))): T[k].append(like(q, P[i])); D[k].append(np.abs(q - P[i]).mean())
    T, D = np.array(T), np.array(D); B = rng.integers(0, len(P), (1000, len(P))); print("   each picture predicted by: average of all others / one picture a cycle away / its piece in the other cycles / as many random others")
    print("     likeness", T.mean(1).round(3), " difference", D.mean(1).round(2), "| the third is better than each of the others in", [f"{100 * np.mean((T[2] - T[k])[B].mean(1) > 0):.1f}% / {100 * np.mean((D[k] - D[2])[B].mean(1) > 0):.1f}%" for k in (0, 1, 3)], "of 1,000 draws (likeness / difference)"); return bins
if __name__ == "__main__":
    k = np.array([i for i in range(14, 450) if i % 3 != 1]); print(len(k), "pictures"); P = load("packed/Second YouTube/♐LANYARD.mp4", "gray")[k].astype(np.float32); Q = load("one-offs/second-channel/♐LANYARD-s-H9-8YWU9c.mp4", "gray")[k].astype(np.float32); rng = np.random.default_rng(1)
    b = main(P, 10, "archive's copy", rng); main(P, 19, "archive's copy", rng); main(Q, 10, "player's copy", rng); np.savez(S / "phase.npz", P=P, bins=b, k=k)
