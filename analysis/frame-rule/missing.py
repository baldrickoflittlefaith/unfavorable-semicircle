"""4 of CHECKS.txt: is a frame of BRINE missing? nice PYTHON -B analysis/frame-rule/missing.py > analysis/frame-rule/missing.txt"""
from core import *
br = [rd(f"brine/{i}") for i in range(16)]; Q = B22(); F = "111/2"; n = 5407
old = place(n, F, cell_of(OLD, F)); L1 = fast(10000, F, OLD); print(f"old rule: {len(L1)} pictures of 10,000, the video has {n}; last {L1[-3:].tolist()}")
late = fast(10000, F, NEW(F) + Fr(20, 37)); print(f"today's ffmpeg with one picture's lateness (the earlier reading, E = {float(NEW(F) + Fr(20, 37)):.3f}): {len(late)} pictures, one more than the video; first {late[:14].tolist()}"); print("old rule: first", old[:14].tolist())
S = lambda k: np.array([D(x, k, Q, 10000 * i).mean() for i, x in enumerate(br)]); vs = lambda k: V(br, [k] * 16, 1000)
d0, v0 = S(old), vs(old); print(f"D, mean log distance (lower is better), and V, likeness one row apart (higher is better)\n   old rule, nothing missing: D {d0.mean():.4f}, V {v0:.4f}")
def say(t, k): d = S(k); print(f"   {t}: D {d.mean():.4f}, V {vs(k):.4f}; the old rule is better in {(d0 < d).sum()} of 16 videos by D", flush=True)
say("today's rule, frame missing at the end", late[:n]); say("today's rule, frame missing at the start", late[1:n + 1])
# inside: every place j, by running sums
A = np.array([D(x, late[:n], Q, 10000 * i) for i, x in enumerate(br)]).mean(0); B = np.array([D(x, late[1:n + 1], Q, 10000 * i) for i, x in enumerate(br)]).mean(0); c = (np.r_[0, np.cumsum(A)] + np.r_[0, np.cumsum(B[::-1])][::-1]) / n; j = int(c.argmin()); say(f"today's rule, frame missing inside, best place of all, after frame {j}", np.r_[late[:j], late[j + 1:n + 1]])
A = np.array([D(x, old, Q, 10000 * i) for i, x in enumerate(br)]).mean(0); o1 = fast(10010, F, OLD)[1:n + 1]; B = np.array([D(x, o1, Q, 10000 * i) for i, x in enumerate(br)]).mean(0); c = (np.r_[0, np.cumsum(A)] + np.r_[0, np.cumsum(B[::-1])][::-1]) / n; j = int(c.argmin()); print(f"   the old rule with a frame missing after frame j: best j = {j} of {n} (D {c[j]:.4f}; j = {n} means none)")
print("direct: how often is the pixel of the rule the nearest in colour of the pixels -3 to +3 around it? Counted where the seven differ by 20 levels or more from it")
for t, a, b in (("frames 0 to 99", 0, 100), ("100 to 2,699", 100, 2700), ("2,700 to 5,306", 2700, 5307), ("5,307 to 5,406", 5307, 5407)):
    w = h = 0
    for i, x in enumerate(br):
        p = 10000 * i + old[a:b]; e = np.stack([np.linalg.norm(x[a:b] - Q[np.clip(p + s, 0, len(Q) - 1)], axis=1) for s in range(-3, 4)], 1); q = np.stack([np.linalg.norm(Q[p] - Q[np.clip(p + s, 0, len(Q) - 1)], axis=1) for s in (-3, -2, -1, 1, 2, 3)], 1).min(1) > 20; w += q.sum(); h += (e[q].argmin(1) == 3).sum()
    print(f"   {t}: {h} of {w}")
