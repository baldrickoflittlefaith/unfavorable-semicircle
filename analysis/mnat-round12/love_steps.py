"""LOVE: every different frame against the next one. python -B love_steps.py RAR ; marks: CHECKS.txt, test 4b."""
from love import *
print("---- steps")
for c, f in (("MP4", glob.glob(RAR + "/*LOVE.mp4")[0]), ("WebM", one("LOVE*"))):
    V = frames(f).astype(float); d = np.abs(np.diff(V, axis=0)).mean((1, 2)); k = [43] + [i + 1 for i in range(43, 435) if d[i] >= 1]; v = [(a, b, round(scene(V[a], V[b]), 3), round(co(gaussian_filter(V[a], 1.2), gaussian_filter(V[b], 1.2)), 3)) for a, b in zip(k, k[1:])]
    print(c, "from, to, likeness, likeness without any slide:", v); print("   lowest %.3f, steps under the limit %d of %d" % (min(q[2] for q in v), sum(q[2] <= lim for q in v), len(v))); print("   control, across cuts: 37 to 43 %.3f, 435 to 436 %.3f, upper left quarter of 655 to 656 %.3f" % (scene(V[37], V[43]), scene(V[435], V[436]), scene(V[655][:16, :16], V[656][:16, :16])), flush=True)
