"""belt_file.py STRANDS.pkl PUB.pkl : which public index is played in the strands of BELT and RATE. Marks: CHECKS.txt, step 3c"""
import sys, pickle, re, collections, numpy as np, warnings; warnings.simplefilter("ignore")
G = "BEB828104B6E8317A17AF696508A30EA CA056A9F4D031477DDF6FB931F865FD2 B5B1DB0D407B8CFA1BFC82A5E207C9F5 0D5502754E59C0B2D4920984325328A6 85B233A843C15F3ACC54228E364AB796".split(); q = pickle.load(open(sys.argv[2], "rb")); st = pickle.load(open(sys.argv[1], "rb"))
for g in G: print(g[:8], [(i, p[0], len(p[1]), p[2]) for i, p in enumerate(q) if g.encode() in p[1]])
def strand(s): m = np.nanmedian(s["M"], 0); p = int(np.nanstd(m[1::2]) > np.nanstd(m[::2])); return m[p::2]
def lay(o, T, L=200, hop=100):
    """rows of L places of the strand on every place of the index: best likeness and place"""
    out = []
    for a in range(0, len(o) - L + 1, hop):
        h = o[a:a + L]
        if np.isfinite(h).mean() < .95 or np.nanstd(h) < .1: continue
        h = np.nan_to_num(h, nan=np.nanmean(h)); h = (h - h.mean()) / np.linalg.norm(h - h.mean()); n = 1 << int(np.ceil(np.log2(len(T) + L))); c = np.fft.irfft(np.fft.rfft(T, n) * np.conj(np.fft.rfft(h, n)), n)[:len(T) - L + 1]; k = np.cumsum(np.r_[0, T]); k2 = np.cumsum(np.r_[0, T * T]); v = np.sqrt(np.maximum(k2[L:] - k2[:-L] - (k[L:] - k[:-L]) ** 2 / L, 1.)); r = c / v; i = int(r.argmax()); out.append((a, i, float(r[i])))
    return out
hold = sorted({i for g in G for i, p in enumerate(q) if g.encode() in p[1]}); T = [np.frombuffer(p[1], "u1").astype(float) for p in q]; T = [np.where(t > 127, t - 256, t) for t in T]; rng = np.random.default_rng(2); rest = [i for i in rng.permutation(len(q)) if i not in hold and len(q[i][1]) > 20000][:40]
if __name__ == "__main__":
    print("indexes with one of the numbers:", hold)
    for n in (8, 25, 60, 66, 1, 0, 3, 28, 26, 32):
        o = strand(st[n]); R = {i: lay(o, T[i]) for i in hold + rest}; med = {i: np.median([x[2] for x in r]) for i, r in R.items() if r}
        if not med: continue
        h = max((i for i in hold if i in med), key=med.get); c = max((i for i in rest if i in med), key=med.get); r = R[h]; line = collections.Counter(x[1] - x[0] for x in r).most_common(3)
        print("strand %d, %d places, %d rows: best holder %d likeness %.3f (rows at 0.95: %.0f%%), distances %s | best of 40 others %.3f (rows at 0.95: %.0f%%)" % (n, len(o), len(r), h, med[h], 100 * np.mean([x[2] > .95 for x in r]), line, med[c], 100 * np.mean([x[2] > .95 for x in R[c]])), flush=True)
