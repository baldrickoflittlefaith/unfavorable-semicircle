"""Checks 5 and 6: inside CULLET's groups of six frames, as its sound spells them, and MOTH's, from video.
nice python -B analysis/cullet-moth/inside_group.py READ.txt > analysis/cullet-moth/inside_group.txt
READ.txt is the reading made by analysis/sound-files/cullet_read.py (cullet_C.txt in its work folder)."""
from base import *
L = open(sys.argv[1], "rb").read().decode().split("\r\n"); Q = np.array([[int(v) for v in s.split(",")] if s.count(",") == 2 and all(s.split(",")) else [-1] * 3 for s in L]); V = load([ONE + "/cullet.rgb"])[:len(Q)]
ok = (Q >= 0).all(1) & (np.abs(Q - V).max(1) <= 4); print("CHECK 5\nlines", len(Q), "| within 4 of the video's own frame, used here: %.3f" % ok.mean())
i = np.flatnonzero(ok[1:] & ok[:-1]); same = (Q[i] == Q[i + 1]).all(1); step = np.abs(Q[i] - Q[i + 1]).max(1); vs = np.abs(V[i] - V[i + 1]).max(1)
print("Steps by place in six (place k is the step from frame k to k+1)\n  place  text same  text over 2  text over 15  video same  video over 15")
for k in range(6): m = i % 6 == k; print("  %5d  %.4f     %.4f       %.4f        %.4f      %.4f" % (k, same[m].mean(), (step[m] > 2).mean(), (step[m] > 15).mean(), (vs[m] == 0).mean(), (vs[m] > 15).mean()))
big = int(np.argmax([(step[i % 6 == k] > 15).mean() for k in range(6)])); s0 = (big + 1) % 6; rep = int(np.argmax([same[i % 6 == k].mean() for k in range(6)])); n = (len(Q) - s0) // 6; G = Q[s0:s0 + 6 * n].reshape(n, 6, 3); g = ok[s0:s0 + 6 * n].reshape(n, 6).all(1)
print("Groups of six start at frame %d; the repeat is the step at place %d; all six well read: %d of %d. Text the same all through: %.4f. Range inside a group, 50/90/99%%: %s levels" % (s0, rep, g.sum(), n, (np.ptp(G[g], 1).max(1) == 0).mean(), np.percentile(np.ptp(G[g], 1).max(1), [50, 90, 99])))
D = G - G.mean(1, keepdims=True)
for r in (96, 191, 192, 193, 384): m = g[r:] & g[:-r]; a, b = D[r:][m].ravel(), D[:-r][m].ravel(); print("  change inside a group against the group %d colours later: correlation %.3f" % (r, np.corrcoef(a, b)[0, 1]))
print("Steps between groups over 8 levels, by place"); M = np.median(G, 1); d = np.abs(np.diff(M, axis=0)).max(1); j = np.flatnonzero(g[1:] & g[:-1])
for q in (2, 4, 8, 16, 32, 64, 3, 5): print("  place in %d:" % q, [round(float((d[j[(j + 1) % q == k]] > 8).mean()), 3) for k in range(q)][:32])
print("\nCHECK 6: rings. Groups with the repeat out, five places p1..p5")
def rings(name, G5, least=1.5):
    size = np.linalg.norm(G5 - G5.mean(1, keepdims=True), axis=2).max(1); H = G5[size >= least]; D = lambda a, b: np.linalg.norm(H[:, a] - H[:, b], axis=1)
    if len(H) < 20: print("  %-22s groups %d, moving %d: too few" % (name, len(G5), len(H))); return
    mid = np.linalg.norm(H[:, 0] + H[:, 2] - H[:, 1] - H[:, 3], axis=1) / 2; r = np.random.default_rng(0); S = np.take_along_axis(H, r.permuted(np.tile(np.arange(5), (len(H), 1)), axis=1)[:, :, None], 1); ms = np.linalg.norm(S[:, 0] + S[:, 2] - S[:, 1] - S[:, 3], axis=1) / 2; sz = size[size >= least]
    print("  %-22s groups %d, moving %d | p5 nearer p1 than p3 is: %.3f | typical distance p1-p2 %.2f p1-p3 %.2f p1-p5 %.2f, size %.2f | middle gap %.2f, places shuffled %.2f" % (name, len(G5), len(H), (D(0, 4) < D(0, 2)).mean(), np.median(D(0, 1)), np.median(D(0, 2)), np.median(D(0, 4)), np.median(sz), np.median(mid), np.median(ms)))
def fives(P):
    """Group start from the big steps, repeat from the smallest step; both by place in six."""
    d = np.abs(np.diff(P, axis=0)).max(1); m = len(d) // 6 * 6; e = d[:m].reshape(-1, 6); c = np.bincount(np.flatnonzero(d > 8) % 6, minlength=6); s = (int(c.argmax()) + 1) % 6; rp = int(np.argmin((e > .5).mean(0))); n = (len(P) - s) // 6
    keep = [k for k in range(6) if (s + k) % 6 != (rp + 1) % 6]; return P[s:s + 6 * n].reshape(n, 6, 3)[:, keep], s, rp, c.tolist()
keep = [k for k in range(6) if (s0 + k) % 6 != (rep + 1) % 6]; rings("CULLET, sound's text", G[g][:, keep].astype(float)); rings("  same, first 300", G[:300][g[:300]][:, keep].astype(float))
F5, s, rp, c = fives(load([ONE + "/cullet.rgb"])); rings("CULLET, video", F5)
F5, s, rp, c = fives(load([ONE + "/stem.rgb"])); rings("STEM, video", F5); rings("  same, first 7", np.repeat(F5[:7], 3, 0)); print("  STEM's first groups:", F5[:3].astype(int).tolist())
print("CULLET's first groups (text | video):")
for q in range(8): print("   ", G[q].tolist(), "|", V[s0 + 6 * q:s0 + 6 * q + 6].astype(int).tolist())
for k in MOTHS:
    f = f"{SERIES}/moth-{k}.rgb"
    if not os.path.exists(f): print("  MOTH %d: only every second frame kept; first: %s" % (k, moth(k)[:9].astype(int).tolist())); continue
    P = load([f]); F5, s, rp, c = fives(P)
    if k % 6 == 0: rings("MOTH %d" % k, F5)
    dd = np.linalg.norm(np.diff(P[:600], axis=0), axis=1); print("  MOTH %d: group start %d, big steps by place %s; first 600 frames: largest step %.1f; first two groups %s" % (k, s, c, dd.max(), P[:12].astype(int).tolist()))
