"""Check 1b: do blocks of 16 make rings round a common corner? nice python -B analysis/cullet-shape/rings.py READ.txt"""
import sys; sys.path.insert(0, "analysis/cullet-shape"); from common import *
V, Q, ok = load(sys.argv[1]); B, votes, uses, vid = blocks(V, Q, ok); n = len(B); T = votes.min((1, 2)) > 0
print("blocks", n, "| all 25 corners from the text:", T.sum(), "| corners agreed by all their readings: %.3f" % (votes == uses)[T].mean(), "| largest gap text to video, median %.1f" % np.median(np.abs(B - vid)[T].max(-1)))
S = dict(top=B[:, 0], bottom=B[:, 4], left=B[:, :, 0], right=B[:, :, 4])
print("side of a block = side of the next block, share of the 5 corners exactly equal (first-to-first | first-to-last)")
g = T[1:] & T[:-1]
for a in S:
    print("  ", a.ljust(7), " ".join("%s %.3f|%.3f" % (b, (S[a][:-1] == S[b][1:]).all(-1)[g].mean(), (S[a][:-1] == S[b][1:][:, ::-1]).all(-1)[g].mean()) for b in S))
near = np.abs(B[1:, 0, 0] - B[:-1, 0, 0]).max(-1) <= 2; cut = np.r_[0, np.nonzero(~near)[0] + 1, n]; size = np.diff(cut)
print("runs of blocks with the same first corner (within 2):", dict(zip(*np.unique(size, return_counts=True))))
cut = rings(B); size = np.diff(cut); print("rings found by the best cut:", len(size), "| blocks in each: count", {int(a): int(b) for a, b in zip(*np.unique(size, return_counts=True))})
nx = np.arange(n) + 1; nx[cut[1:] - 1] = cut[:-1]; gap = np.abs(B[:, 0] - B[nx, :, 0]).max(-1); tt = T & T[nx]; last = np.zeros(n, bool); last[cut[1:] - 1] = True
for name, m in (("inside a ring", ~last), ("last block to the first of its ring", last)): print("  %-36s all 5 corners exactly equal %.3f, at least 4 %.3f (from the text, %d joins); median gap within 2 levels, all blocks %.4f" % (name, (gap == 0).all(1)[m & tt].mean(), ((gap == 0).sum(1) >= 4)[m & tt].mean(), (m & tt).sum(), (np.median(gap, 1) <= 2)[m].mean()))
bad = np.nonzero(np.median(gap, 1) > 2)[0]; print("  joins that fail:", len(bad), "at blocks", bad.tolist()[:60])
r = np.random.default_rng(2); print("control: blocks in random order, rings then found:"); p = r.permutation(n); c2 = rings(B[p]); nx2 = np.arange(n) + 1; nx2[c2[1:] - 1] = c2[:-1]; print("  joins within 2 levels %.4f" % (np.median(np.abs(B[p][:, 0] - B[p][nx2, :, 0]).max(-1), 1) <= 2).mean())
print("rings that are not of 4, in order (ring number: blocks):", {int(i): int(s) for i, s in enumerate(size) if s != 4})
