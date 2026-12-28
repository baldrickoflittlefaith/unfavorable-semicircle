"""real7.py : error on known bytes of the list in the real sounds (CLEAN 2, 3, 4, 6 at 4:45), by class"""
import lib7; lib7.FLOOR = 7.
from bed7 import *
def where(n, kind):
    """second of the list's first play: from the likeness with the list, near 285.49 + 1528/200"""
    x = left(video(n, kind), 284., 322.); best = max((np.corrcoef(grid(x, s, 200, 767)[:, 0], T)[0, 1], s) for s in np.arange(8.6, 9.7, .0005)); return x, best
if __name__ == "__main__":
    for n, kind in ((2, "webm"), (3, "webm"), (2, "mp4"), (3, "mp4")):
        try: x, (c, s0) = where(n, kind)
        except Exception as e: print(n, kind, type(e).__name__); continue
        r = []
        for ds in np.arange(-.03, .031, .01):
            Y = np.mean([grid(x, s0 + ds / 200, 200, 767, o)[100:667] for o in (0, 2299, 4604)], 0); q, sd, m = solve(P, Y, held={i - 100: T[i] for i in LE if 100 <= i < 667}, ctx=(T[100-LAG:100], T[667:667+LAG])); r.append((m, ds, q))
        m, ds, q = min(r, key=lambda t: t[0]); d = q - T[100:667]; t = T[100:667]; print("CLEAN %d %s list at %.4f s, likeness %.4f, misfit %.2f" % (n, kind, 284 + s0 + ds / 200, c, m), end="")
        for nm, a, b in (("digits and marks", 33, 64), ("capitals", 65, 90), ("small letters", 97, 122), ("over 127", 128, 255)):
            w = (t >= a) & (t <= b); print(" | %s %d: right %.2f mean %+.2f RMS %.2f" % (nm, w.sum(), (abs(d[w]) < .5).mean(), d[w].mean(), np.sqrt((d[w]**2).mean())), end="")
        print(flush=True)
