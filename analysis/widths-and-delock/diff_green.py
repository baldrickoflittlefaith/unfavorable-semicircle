"""What is in DIFF's green? Checks chosen before looking: flat spread, likeness at every shift, and whether adding or taking away
the text (at every shift) leaves something less even than chance. Also draws it 32 wide (1,024 = 32 x 32)."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
a, _, _ = undo_rate(raw601(ARCH + "♐DIFF.webm", "diff")); a = a[1:]; n = len(a); g = a[:, 1]; print("letters", n, "(the first frame's repeat dropped)")
rng = np.random.default_rng(0); h = lambda v, k=32: ((np.bincount((np.asarray(v) % 256 * k / 256).astype(int), minlength=k) - n / k) ** 2 / (n / k)).sum()
print("green: mean %.1f (even spread 127.5), spread %.1f (73.9), lowest %.0f highest %.0f; unevenness over 32 bins %.1f (chance 31 +- 8)" % (g.mean(), g.std(), g.min(), g.max(), h(g.clip(0, 255))))
sim = lambda v: np.abs([np.corrcoef(v[k:], v[:-k])[0, 1] * np.sqrt(n - k) for k in range(1, n // 2)])
s = sim(g); sh = [sim(rng.permutation(g)).max() for _ in range(200)]; k = np.argsort(-s)[:4]; print("likeness to itself, shifts 1-%d: best" % (n // 2 - 1), [(int(i) + 1, round(float(s[i]), 2)) for i in k], "spreads; best of a shuffle: middle %.2f, 95%% below %.2f" % (np.median(sh), np.percentile(sh, 95)))
q = np.rint(a[:, [0, 2]] / 16); c = q[:, 0] * 16 + q[:, 1]
for nm, f in (("green - letter", lambda k: g - np.roll(c, k)), ("green + letter", lambda k: g + np.roll(c, k))):
    v = np.array([h(f(k)) for k in range(n)]); w = [max(h(rng.permutation(g) - np.roll(c, k)) for k in range(n)) for _ in range(20)]; print(nm, "at every shift: at no shift %.1f, most uneven %.1f at %d; best of %d for shuffled green: middle %.1f, highest %.1f" % (v[0], v.max(), v.argmax(), n, np.median(w), max(w)))
for nm, v in (("red", a[:, 0]), ("blue", a[:, 2]), ("letter", c)): print("green against", nm, "%.3f" % np.corrcoef(g, v)[0, 1], "(chance +-%.3f)" % (n ** -.5))
print("neighbouring differences: rises in a row", int(((np.diff(g)[1:] > 0) == (np.diff(g)[:-1] > 0)).sum()), "of", n - 2, "(chance one third)")
Image.fromarray(g[:1024].clip(0, 255).reshape(32, 32).astype(np.uint8)).resize((320, 320), 0).save(HERE + "/diff-green-32.png")
