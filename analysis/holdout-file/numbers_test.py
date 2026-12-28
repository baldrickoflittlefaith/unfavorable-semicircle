"""numbers_test.py BYTES.npz KEY.npy : prediction (c) and the pair test, on the free points. Four readings of a record; likeness of a channel's number with the next one, and share of partner jumps that go with a wrap of the low byte."""
import sys, numpy as np
B = np.load(sys.argv[1])["b"]; key = np.load(sys.argv[2], allow_pickle=True).item(); r = lambda x: np.corrcoef(x[1:], x[:-1])[0, 1]
print("sign  pairs agree (places 0-1, 1-2, 2-3, 3-0)   | best pairing, likeness to the next number of the channel: low first, high first; other pairing: low first, high first | flips of the high byte: low byte before and after, in the direction of a wrap")
for g in sorted(key):
    b = B[g][:4996]; s = b > 128; p = [np.mean(s[a:-1][::4][:1240] == s[a+1:][::4][:1240]) for a in range(4)]; o = []
    for cut in (0, 1):
        for hf in (0, 1):
            c = b[cut:cut+4992].reshape(-1, 4); q = []
            for ch in (0, 2): lo, hi = (c[:, ch], c[:, ch+1]) if not hf else (c[:, ch+1], c[:, ch]); q.append(r(lo-256.*(hi > 128)))
            o.append(q)
    best = 0 if sum(o[0]) > sum(o[2]) else 1; c = b[best:best+4992].reshape(-1, 4); w = []
    for ch in (0, 2):
        h = c[:, ch+1] > 128; f = np.flatnonzero(h[1:] != h[:-1]); d = c[f+1, ch]-c[f, ch]; w += list(np.where(h[f+1], d, -d) > 0)
    print("%-4r" % key[g], np.round(p, 2), "| cut", best, "low first %.2f %.2f  high first %.2f %.2f | other cut %.2f %.2f, %.2f %.2f | %.2f of %d" % (*o[2*best], *o[2*best+1], *o[2-2*best], *o[3-2*best], np.mean(w), len(w)))
