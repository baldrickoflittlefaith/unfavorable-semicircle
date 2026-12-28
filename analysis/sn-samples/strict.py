"""strict.py : 0.18 s of BROTHER 32 (left, 1.15 s) over whole soundtracks at every speed, with everything down to 0.2 listed, copies or not, and the same over other series."""
import whole; from match import *
x = load("BR32")[:, 0]
def show(n, y, s):
    F = Lib(y, SR[s], LIM[s]); F.y = y; r, _ = whole.places(x, 8000, 1.15, .18, 1800, F, LIM[s], .2); r.sort(key=lambda z: -z[1]); c = [z for z in r if z[3] < z[1] / 2 and z[1] >= .45]; o = [z for z in r if z not in c]
    print(n, "copies:", " ".join("%+.2f:%.2f@%.2f(%.2f)" % (12 * np.log2(z[0]), z[1], z[2], z[3]) for z in c), "| best other: " + (" ".join("%+.2f:%.2f(%.2f)" % (12 * np.log2(z[0]), z[1], z[3]) for z in o[:2]) or "under 0.2"), flush=True)
for k, c in (("BE12", 0), ("BE12", 1), ("BE14", 0), ("BE14", 1), ("BE15", 1), ("BE16", 1), ("BE20", 0), ("BR16", 0), ("BR32", 0)): show(k + "LR"[c], load(k)[:, c], k[:2])
y, w = others("BE", 1500); h = len(y) // 4
for i in range(4): show("other series %d" % i, y[i * h:(i + 1) * h], "BE")
