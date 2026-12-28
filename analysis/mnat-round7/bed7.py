"""bed7.py : test bed on the list in CLEAN 2: nothing given with a pull, or line ends given"""
import lib7; lib7.FLOOR = 7.
from short7 import *
x = left(video(2), 284.49426, 321.1); LE = {i for i in range(767) if T[i] in (10, 13)}
def play(o, s, ridge, ends):
    Y = grid(x, 1 + s / 200, 200, 767, o); a, b = 100, 667; Y = Y[a:b]
    return solve(P, Y, held={i - a: T[i] for i in LE if a <= i < b} if ends else {}, ctx=(T[a-LAG:a], T[b:b+LAG]), ridge=ridge)
if __name__ == "__main__":
    for ends in (False, True):
        r = []
        for ridge in (1e-5, 1e-4, 1e-3, 3e-3, 1e-2, 3e-2, 1e-1):
            for s in np.arange(.14, .23, .01):
                q, sd, m = play(1528, s, ridge, ends); d = (q - T[100:667])[T[100:667] > 13]; r.append((np.sqrt((d**2).mean()), ridge, round(s, 2), m))
        e, ridge, s, m = min(r); print("line ends given:", ends, "| play 1: RMS %.2f ridge %g start %.2f misfit %.3f" % (e, ridge, s, m))
        for o in (3827, 6132):
            q, sd, m = play(o, s, ridge, ends); d = (q - T[100:667])[T[100:667] > 13]; print("   play at %d: %d characters, rounded right %.3f, RMS %.2f, worst %.2f, mean %+.2f, misfit %.3f" % (o, len(d), (abs(d) < .5).mean(), np.sqrt((d**2).mean()), abs(d).max(), d.mean(), m), flush=True)
        Y = np.mean([grid(x, 1 + s / 200, 200, 767, o)[100:667] for o in (1528, 3827, 6132)], 0); q, sd, m = solve(P, Y, held={i - 100: T[i] for i in LE if 100 <= i < 667} if ends else {}, ctx=(T[100-LAG:100], T[667:667+LAG]), ridge=ridge)
        for nm, w in (("all", T[100:667] > 13), ("bytes 40 to 126", (T[100:667] > 32) & (T[100:667] < 127)), ("bytes over 127", T[100:667] > 127)):
            d = (q - T[100:667])[w]; print("   mean of three plays, %-16s %d, rounded right %.3f, RMS %.2f, worst %.2f, mean %+.2f" % (nm, len(d), (abs(d) < .5).mean(), np.sqrt((d**2).mean()), abs(d).max(), d.mean()))
